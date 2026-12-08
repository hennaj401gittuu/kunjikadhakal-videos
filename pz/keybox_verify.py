"""Key-in-box logic riddle: key in exactly one of 3 boxes; labels: 1 'not here', 2 'not here', 3 'key is in box 2'.
Exactly ONE label true. Which box? Brute force -> must be unique."""
def labels(k): return [k != 1, k != 2, k == 2]
def solve(n_true=1):
    return [k for k in (1, 2, 3) if sum(labels(k)) == n_true]
if __name__ == '__main__':
    s = solve(); print('answers', s); assert s == [1]
    for k in (1, 2, 3): print(k, labels(k))
