class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #need to store indices
        map = dict()
        #get a map of distance to target and index
        #check if map contains the distance, then return the index
        for i in range(len(nums)):
            targetDist = target - nums[i]
            if targetDist in map:
                return [map.get(targetDist), i]
            map[nums[i]] = i
        
        return [0, 0]
            
