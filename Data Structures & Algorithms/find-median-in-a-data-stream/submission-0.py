from heapq import *

class MedianFinder:
    def __init__(self):
        self.max_heap_left = []   # left half
        self.min_heap_right = []   # right half
        self.left_size = 0
        self.right_size = 0
        
    def addNum(self, num: int) -> None:
        # by default add to left
        heappush_max(self.max_heap_left, num)
        self.left_size += 1

        if self.left_size > 0 and self.right_size > 0:
            if not self.max_heap_left[0] <= self.min_heap_right[0]:
                heappush(self.min_heap_right, heappop_max(self.max_heap_left))
                self.left_size -= 1
                self.right_size += 1
        
        while self.right_size - self.left_size >= 2:
            heappush_max(self.max_heap_left,heappop(self.min_heap_right))
            self.right_size -= 1
            self.left_size += 1

        while self.left_size - self.right_size >= 2:
            heappush(self.min_heap_right,heappop_max(self.max_heap_left))
            self.right_size += 1
            self.left_size -= 1

    def findMedian(self) -> float:
        size = self.left_size + self.right_size
        left_val = self.max_heap_left[0] if self.left_size > 0 else 0
        right_val = self.min_heap_right[0] if self.right_size >0 else 0
        if size%2 == 0:
            return (left_val+right_val)/2.0
        else:
            if self.left_size > self.right_size:
                return left_val
            else:
                return right_val


        
        