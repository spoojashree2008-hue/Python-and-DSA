class Solution:
    def shuffle(self, nums, n):
        result = []

        for i in range(n):
            result.append(nums[i])
            result.append(nums[i + n])

        return result

obj = Solution()

print(obj.shuffle([2, 5, 1, 3, 4, 7], 3))
print(obj.shuffle([1, 2, 3, 4, 4, 3, 2, 1], 4))
print(obj.shuffle([1, 1, 2, 2], 2))