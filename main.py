import sys, os, glob

def solve(data):
    nums = list(map(int, data.split()))
    if len(nums) < 2:
        return ''
    n, m = nums[0], nums[1]
    edges = []
    vals = nums[2:2 + 3 * m]
    for i in range(0, len(vals) - 2, 3):
        u, v, w = vals[i], vals[i+1], vals[i+2]
        if u != v and 0 <= u < n and 0 <= v < n:
            edges.append((w, u, v))
    if n <= 1:
        return '0\n' if n == 1 else '-1\n'
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    total = 0; taken = 0
    for w, u, v in edges:
        ru = find(u); rv = find(v)
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w; taken += 1
            if taken == n - 1:
                break
    return (str(total) if taken == n - 1 else '-1') + '\n'

def main():
    a = sys.argv[1:]
    if len(a) >= 2:
        with open(a[0], 'rb') as f: data = f.read()
        with open(a[1], 'w') as f: f.write(solve(data))
    elif len(a) == 1 and os.path.isfile(a[0]):
        with open(a[0], 'rb') as f: sys.stdout.write(solve(f.read()))
    elif os.path.isdir('/input'):
        os.makedirs('/output', exist_ok=True)
        for p in sorted(glob.glob('/input/*.in')):
            with open(p, 'rb') as f: data = f.read()
            name = os.path.splitext(os.path.basename(p))[0] + '.out'
            with open(os.path.join('/output', name), 'w') as f: f.write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))

if __name__ == '__main__':
    main()
