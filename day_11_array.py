class Solution:
    def runningSum(self, nums):
        result = []
        total = 0

        for i in nums:
            total += i
            result.append(total)

        return result

obj = Solution()

print(obj.runningSum([1, 2, 3, 4]))
print(obj.runningSum([1, 1, 1, 1, 1]))
print(obj.runningSum([3, 1, 2, 10, 1]))