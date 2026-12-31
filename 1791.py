class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        for i in range(2):
            if i==0:
                a=edges[0][0]
                b=edges[0][1]
                continue
            if i==1:
                if edges[1][0]==a or edges[1][1]==a:
                    return a
                else:
                    return b   
