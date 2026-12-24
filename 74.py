class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        rows,cols=len(matrix),len(matrix[0])
        left,right=0,rows*cols-1
        while(left<=right):
            mid=left+(right-left)//2
            r,c=divmod(mid,cols)
            val=matrix[r][c]
            if target==val:
                return True
            if target<val:
                right=mid-1 
            if target>val:
                left=mid+1
        return False                   
