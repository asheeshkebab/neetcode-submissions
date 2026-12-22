
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        map = dict()
        returnList = []

        for i in nums:
            if i in map:
                map[i] = 1 + map[i]
            else:
                map[i] = 1

        while k > 0:
            returnList.append(max(map, key = map.get))
            map[max(map, key = map.get)] = -10^5
            k = k - 1

        return returnList


        

        