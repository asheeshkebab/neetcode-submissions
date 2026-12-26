class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        returnList = []
        i = 0
        j = len(numbers) - 1
        pracSum = numbers[0] + numbers[- 1]

        while pracSum != target:
            
            if pracSum > target:
                j -= 1
                pracSum = numbers[i] + numbers[j]
            
            if pracSum < target:
                i += 1
                pracSum = numbers[i] + numbers[j]
        
        returnList.append(i + 1)
        returnList.append(j + 1)
        return returnList


            


        