import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = nums
        heapq.heapify(heap)
        for i in range(len(nums)):
            if len(heap) == k:
                return heap[0]
            heapq.heappop(heap)