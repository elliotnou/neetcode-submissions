class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = nums[:k]
        heapq.heapify(heap)

        for n in nums[k:]:
            heapq.heappush(heap, n)
            heapq.heappop(heap)
        
        return heap[0]
        

        