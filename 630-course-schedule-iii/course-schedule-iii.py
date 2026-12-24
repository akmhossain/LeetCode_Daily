class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:
        # max heap, remove the top (most consuming if overflow)

        courses.sort(key = lambda x:x[1])
        heap = []
        total_time = 0

        for dur,last in courses:
            heapq.heappush(heap, -dur)
            total_time += dur

            if total_time > last:
                top = heapq.heappop(heap)
                total_time += top
        
        return len(heap)

  
        # Operation	Syntax	Time Complexity	Description
        # Build Heap
        #     heapq.heapify(lst)	O(n)	Rearranges an existing list into a valid min-heap in-place.
        # Peek Min
        #     heap[0]	O(1)	Accesses the smallest element without removing it.
        # Insert
        #     heapq.heappush(heap, val)	\(O(\log n)\)	Adds an item and bubbles it up to maintain heap order.
        # Pop Min
        #     heapq.heappop(heap)	\(O(\log n)\)	Removes and returns the smallest item, then rebalances.
        # Push & Pop
        #     heapq.heappushpop(heap, val)	\(O(\log n)\)	Pushes a new item, then pops the smallest (faster than calling both).
