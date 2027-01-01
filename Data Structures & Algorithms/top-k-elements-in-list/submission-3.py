class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        import heapq

        count = {}

        for num in nums:
            
            count[num] = 1 + count.get(num, 0)

        heap = []

        for num, count in count.items():
            
            heapq.heappush(heap, (count, num))

            if len(heap) > k:
                
                heapq.heappop(heap)
        
        return [num for count, num in heap]
        