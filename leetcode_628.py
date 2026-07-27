PROBLEM_NUMBER = 628 
PROBLEM_NAME = 'Maximum Product of Three Numbers'

PROBLEM = 'Given an integer array nums, find three numbers whose product is maximum and return the maximum product.'


class Solution(object):
    def maximumProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max1 = max2 = max3 = float('-inf')  # Creating 3 variables & assigning to Negative Infinity Float number
                                            # float('-inf') represents a value lower than any other numeric value.
                                            # This setup is usually used to find the maximum values in a dataset.
                                            # Inshort if you want to find maximum values in positive numbers use float('-inf')


        min1 = min2 = float('inf')          # Creating 2 variables & assigning to Positive Infinity Float number
                                            # float('inf') represents a value greater than any other numeric value.
                                            # This setup is usually used to find the minimum values in a dataset.
                                            # Inshort if you want to find minimum values in positive numbers use float('inf')

        for n in nums:                      # Iterating Through out the Elements

            # Finding Maximum 3 Numbers
            if n >= max1:                   # Check whether given n is grater than max1 or max2 or max3.
                                            # Assign Values accordingly as max1 or max2 or max3 represents or contain a lower value or -infinity
                max3 = max2
                max2 = max1
                max1 = n
                # print(f'max3 = {max3}, max2 = {max2}, max1 = {max1}')
                # print()

            elif n >= max2:
                max3 = max2
                max2 = n
                # print(f'max3 = {max3}, max2 = {max2}, max1 = {max1}')
                # print()

            elif n >= max3:
                max3 = n
                # print(f'max3 = {max3}, max2 = {max2}, max1 = {max1}')
                # print()

            # Finding Minimum 2 Numbers
            if n <= min1:                   # Check whether given n is lesser than min1 or min2.
                                            # Assign Values accordingly as min1 or min2 represents or contain a greater value or +infinity

                min2 = min1
                min1 = n
                # print(f'min2 = {min2}, min1 = {min1}')
                # print()

            elif n <= min2:
                min2 = n
                # print(f'min2 = {min2}, min1 = {min1}')
                # print()

        if (max1 * max2 * max3) > (min1 * min2):
            return (max1 * max2 * max3)
        return min1 * min2


        #---------------------- or ------------------------#
        # ANOTHER WAY
        # sorted_nums = sorted(nums)
        # return max(sorted_nums[-1]*sorted_nums[-2]*sorted_nums[-3],sorted_nums[0]*sorted_nums[1]*sorted_nums[-1])
        
# ob = Solution()
# print(ob.maximumProduct([-9,2,3,-2,5]))
