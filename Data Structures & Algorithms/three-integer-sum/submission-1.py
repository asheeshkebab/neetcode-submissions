class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        returnList = []

        newNums = sorted(nums)

        for i in range(len(newNums) - 2):

            if i > 0 and newNums[i] == newNums[i - 1]:
                continue
            
            j = 1 + i
            k = len(newNums) - 1
            newTarget = 0 - newNums[i]


            while j < k:
                pracSum = newNums[j] + newNums[k]


                if pracSum > newTarget:
                    k -= 1
                    pracSum = newNums[j] + newNums[k]
                elif pracSum < newTarget:
                    j += 1
                    pracSum = newNums[j] + newNums[k]
                else:
                    returnList.append([newNums[i], newNums[j], newNums[k]])
                    j+= 1
                    k -= 1

                    while j < k and newNums[j] == newNums[j - 1]:
                        j += 1
                    while j < k and newNums[k] == newNums[k + 1]:
                        k -= 1
                    

                
        
        return returnList
                
            



        


        