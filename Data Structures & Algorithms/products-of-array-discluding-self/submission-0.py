class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        returnList = []
        product = 1

        for i in nums:
            product = product * i
        
        for j in range(len(nums)):

            if nums[j] == 0:
                newProduct = 1
                for k in range(len(nums)):
                    if k != j:
                        newProduct = newProduct * nums[k]
                returnList.append(newProduct)
            else:
                returnList.append(round(product / nums[j]))
        
        return returnList

        