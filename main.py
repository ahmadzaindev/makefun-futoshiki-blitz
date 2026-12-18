# Queue-Driven Bitmask Futoshiki: bound propagation + hidden singles + MRV
#
# Each cell holds a bitmask of its possible values. A work queue drives
# propagation to a fixed point: a cell reduced to one value removes that
# value from its row and column, and every inequality a < b trims a to
# below b's largest possible value and b to above a's smallest, through
# empty cells too -- the deduction a plain backtracker never makes.
# When the queue drains, rows and columns are scanned for hidden
# singles (a value that fits in only one cell of its line). Search
# branches on the cell with the fewest values left (MRV), copying the
# mask list, so no undo bookkeeping is needed. Every puzzle has exactly
# one solution, so the first complete grid found is the answer.
import os
import sys
from os import listdir, path


_STRUCTURE = {}


def _structure(n):
    """Peers and lines for size n, built once per batch: a test holds
    up to 32 puzzles, most of them the same size."""
    cached = _STRUCTURE.get(n)
    if cached is None:
        # Peers: same row or column, without the cell itself.
        peers = []
        for r in range(n):
            for c in range(n):
                peers.append([r * n + k for k in range(n) if k != c] +
                             [k * n + c for k in range(n) if k != r])
        # Lines for the hidden-single scan: each row, then each column.
        lines = [[r * n + k for k in range(n)] for r in range(n)]
        lines += [[k * n + c for k in range(n)] for c in range(n)]
        cached = (peers, lines)
        _STRUCTURE[n] = cached
    return cached


def solve(n, givens, less):
    """givens: list of n*n ints (0 = empty). less: list of (a, b) cell
    index pairs meaning value[a] < value[b]. Returns list of n*n ints."""
    full = (1 << n) - 1
    peers, lines = _structure(n)
    # Inequality neighbours: greater[a] = cells that must exceed a,
    # smaller[b] = cells that must stay below b.
    greater = [[] for _ in range(n * n)]
    smaller = [[] for _ in range(n * n)]
    for a, b in less:
        greater[a].append(b)
        smaller[b].append(a)

    masks = [full] * (n * n)
    queue = []
    for i, v in enumerate(givens):
        if v:
            masks[i] = 1 << (v - 1)
            queue.append(i)
    # Every cell starts queued once so inequalities trim before search.
    queue.extend(range(n * n))

    def propagate(masks, queue):
        """Drive masks to a fixed point. False on contradiction."""
        in_queue = bytearray(n * n)
        for i in queue:
            in_queue[i] = 1
        head = 0
        while True:
            while head < len(queue):
                i = queue[head]
                head += 1
                in_queue[i] = 0
                m = masks[i]
                if m == 0:
                    return False
                if m & (m - 1) == 0:
                    # Singleton: its value leaves the row and column.
                    for p in peers[i]:
                        pm = masks[p]
                        if pm & m:
                            pm &= ~m
                            if pm == 0:
                                return False
                            masks[p] = pm
                            if not in_queue[p]:
                                in_queue[p] = 1
                                queue.append(p)
                # Inequality bounds through this cell, filled or not.
                # i < b: b must exceed i's smallest possible value.
                low = (m & -m).bit_length()  # smallest value in m
                keep_above = full ^ ((1 << low) - 1)
                for b in greater[i]:
                    bm = masks[b]
                    trimmed = bm & keep_above
                    if trimmed != bm:
                        if trimmed == 0:
                            return False
                        masks[b] = trimmed
                        if not in_queue[b]:
                            in_queue[b] = 1
                            queue.append(b)
                # a < i: a must stay below i's largest possible value.
                high = m.bit_length()  # largest value in m
                keep_below = (1 << (high - 1)) - 1
                for a in smaller[i]:
                    am = masks[a]
                    trimmed = am & keep_below
                    if trimmed != am:
                        if trimmed == 0:
                            return False
                        masks[a] = trimmed
                        if not in_queue[a]:
                            in_queue[a] = 1
                            queue.append(a)
            # Queue drained: look for hidden singles in each line.
            found = False
            for line in lines:
                # Count, per value, in how many cells of the line it fits.
                seen_once = 0
                seen_twice = 0
                for i in line:
                    m = masks[i]
                    seen_twice |= seen_once & m
                    seen_once |= m
                singles = seen_once & ~seen_twice
                if seen_once != full:
                    return False  # some value fits nowhere in this line
                while singles:
                    bit = singles & -singles
                    singles ^= bit
                    for i in line:
                        if masks[i] & bit:
                            if masks[i] != bit:
                                masks[i] = bit
                                if not in_queue[i]:
                                    in_queue[i] = 1
                                    queue.append(i)
                                found = True
                            break
            if not found:
                return True

    def search(masks, queue):
        if not propagate(masks, queue):
            return None
        # Branch on the undecided cell with the fewest values (MRV).
        best = -1
        best_count = n + 1
        for i, m in enumerate(masks):
            count = m.bit_count()
            if 1 < count < best_count:
                best = i
                best_count = count
                if count == 2:
                    break
        if best < 0:
            return masks  # every cell decided: the unique solution
        m = masks[best]
        while m:
            bit = m & -m
            m ^= bit
            child = masks[:]
            child[best] = bit
            solved = search(child, [best])
            if solved is not None:
                return solved
        return None

    solved = search(masks, queue)
    return [m.bit_length() for m in solved]


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = listdir(in_dir)[0]
    with open(path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    pos = 1
    out_lines = []
    for _ in range(nums[0]):
        n, k = nums[pos], nums[pos + 1]
        pos += 2
        givens = nums[pos:pos + n * n]
        pos += n * n
        less = []
        for _ in range(k):
            r1, c1, r2, c2 = nums[pos:pos + 4]
            pos += 4
            less.append((r1 * n + c1, r2 * n + c2))
        grid = solve(n, givens, less)
        for r in range(n):
            out_lines.append(" ".join(map(str, grid[r * n:(r + 1) * n])))
    os.makedirs(out_dir, exist_ok=True)
    with open(path.join(out_dir, name.replace(".in", ".out")), "w") as fh:
        fh.write("\n".join(out_lines) + "\n")


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
