class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        seen = defaultdict(int)
        for c in arr:
            seen[c] += 1
        arr = []
        for i, j in seen.items():
            if j == 1:
                arr.append(i)
        if len(arr) < k:
            return ""
        else:
            return arr[k-1]