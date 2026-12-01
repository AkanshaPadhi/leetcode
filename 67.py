class Solution:
    def addBinary(self, a: str, b: str) -> str:
        carry=0
        result=[]
        a=a[::-1]
        b=b[::-1]

        for i in range(max(len(a),len(b))):
            if i<len(a):
                A=int(a[i])
            else:
                A=0
            if i<len(b) :          
                B=int(b[i])
            else:
                B=0
            total=A+B+carry
            result.append(str(total%2))
            carry=total//2
        if carry:
            result.append('1')  
        return ''.join(result[::-1])
         
       

