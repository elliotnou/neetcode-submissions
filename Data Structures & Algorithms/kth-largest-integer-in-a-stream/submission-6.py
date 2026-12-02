class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.minheap, self.k = nums, k
        heapq.heapify(self.minheap)
        while len(self.minheap) > self.k: # truncate it to len k
            heapq.heappop(self.minheap)
        

    def add(self, val: int) -> int:
        # to immediately return the k-th largest integer int he stream, the top of the heap MUST be the kth largest. this means we maintain a minHeap of maximum length k.
        heapq.heappush(self.minheap, val)
        while len(self.minheap) > self.k:
            heapq.heappop(self.minheap)
        
        return self.minheap[0]
        
