class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        def dig_summ(number):
            tot = 0
            while number > 0:
                unit = number % 10
                tot += unit
                number //= 10
            return tot
        freq = defaultdict(int)
        count = 0
        for j in range(len(nums)):

            if j - d >= 0:
                s = dig_summ(nums[j - d])
                freq[s] += 1

            curr_sum = dig_summ(nums[j])
            count += freq[curr_sum]

        return count