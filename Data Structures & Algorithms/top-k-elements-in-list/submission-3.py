from queue import PriorityQueue

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        pq = PriorityQueue()
        hashmap = {}

        for num in nums:
            hashmap[num] = hashmap.get(num, 0) + 1

        for key in hashmap:
            pq.put((hashmap[key], key))

            if pq.qsize() > k:
                pq.get()

        ans = []

        while not pq.empty():
            ans.append(pq.get()[1])

        return ans