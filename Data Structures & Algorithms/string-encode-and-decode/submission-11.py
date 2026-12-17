class Solution:

    def encode(self, strs):
        s=""
        for i in strs:
            s+=str(len(i))
            s+="#"
            s+=(i)
        return s                                                            
    def decode(self, s):
        i=0
        res=[]
        while i<len(s):
            j=i
            while s[j]!="#":
                j+=1
            length=int(s[i:j])
            res.append(s[j+1:j+1+length])
            i=j+1+length
        return res