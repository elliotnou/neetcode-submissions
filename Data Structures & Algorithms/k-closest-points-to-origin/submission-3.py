class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # let us store a heap with MAX k items

        # keep adding the computed distances into the heap WITH its x, y
        # if length of heap > k, pop and add

        ret = []
        heap = []
        for p in points:
            x, y = p
            heapq.heappush(heap, (-(x**2 + y**2), x, y))
            if len(heap) > k:
                heapq.heappop(heap)

        for h in heap:
            d, x, y = h
            ret.append([x, y])
        return ret



