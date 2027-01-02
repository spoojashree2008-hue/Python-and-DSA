class Solution:
    def maximumWealth(self, accounts):
        max_wealth = 0

        for customer in accounts:
            wealth = sum(customer)

            if wealth > max_wealth:
                max_wealth = wealth

        return max_wealth

obj = Solution()

print(obj.maximumWealth([[1, 2, 3], [3, 2, 1]]))
print(obj.maximumWealth([[1, 5], [7, 3], [3, 5]]))
print(obj.maximumWealth([[2, 8, 7], [7, 1, 3], [1, 9, 5]]))