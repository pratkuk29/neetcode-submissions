class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #steps get l,r for each array within matrix

        row = []
        l = 0
        r = 0

        for arr in matrix:
            first = arr[0]
            last = arr[-1]
            if target >= first and target <= last:
                row = arr
                l = 0
                r = len(arr) - 1
                break
        
        if not row:
            return False

        while l <= r:
            mid = (l + r) // 2
            print(mid, row[mid])

            if row[mid] == target:
                return True
            
            if row[mid] < target:
                l = mid + 1
            elif row[mid] > target:
                r = mid - 1
        
        return False