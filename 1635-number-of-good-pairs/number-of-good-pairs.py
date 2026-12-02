class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        '''
        have a count. add only when i find a duplicate of another number it can pair with. 1 - 0, 1,1 - 1  1,1,1 - 2, 
        add the count to the total number of frequency of that number before
        '''
        dict = {}
        count = 0
        for num in nums:
            if num not in dict:
                dict[num] = 1
            else:
                count += dict[num]
                dict[num] += 1
        return count
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna