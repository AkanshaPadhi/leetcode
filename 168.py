class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        title=""
        while columnNumber>0:
            columnNumber-=1
            rem=(columnNumber%26)   
            columnNumber//=26
            title+=chr(rem+65)   
        return title[::-1]    
        
