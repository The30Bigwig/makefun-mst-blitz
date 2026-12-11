import sys

def solve(n, edges):
    """Kruskal over pre-sorted packed edges: key = (w << 2b) | (u << b) | v."""
    b = max(1, (n - 1).bit_length())
    mask = (1 << b) - 1
    parent = list(range(n))
    size = [1] * n
    total = taken = 0
    for k in edges:
        u = (k >> b) & mask
        v = k & mask
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += k >> (2 * b)
            taken += 1
            if taken == n - 1:
                break
    return total if taken == n - 1 else -1

def main():
    data = sys.stdin.buffer.read()
    if not data.split():
        return
    # Large inputs: numpy parses and sorts far faster than pure Python,
    # enough to repay its import cost. Small inputs skip the import.
    if len(data) > 2_000_000:
        try:
            import numpy as np
            a = np.fromstring(data, dtype=np.int64, sep=" ")
            n, m = int(a[0]), int(a[1])
            e = a[2:2 + 3 * m].reshape(m, 3)
            b = max(1, (n - 1).bit_length())
            if b > 21 or (m and int(np.abs(e[:, 2]).max()) >= (1 << (62 - 2 * b))):
                raise ValueError("packed key would overflow int64")
            e = e[np.argsort(e[:, 2], kind="stable")]
            packed = ((e[:, 2] << (2 * b)) | (e[:, 0] << b) | e[:, 1]).tolist()
            print(solve(n, packed))
            return
        except Exception:
            pass  # fall through to the pure-Python path
    d = list(map(int, data.split()))
    n = d[0]
    b = max(1, (n - 1).bit_length())
    it = iter(d[2:])
    edges = sorted((w << (2 * b)) | (u << b) | v for u, v, w in zip(it, it, it))
    print(solve(n, edges))

if __name__ == "__main__":
    main()
