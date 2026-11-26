class Solution:
    def reverseBits(self, n: int) -> int:
        nbin = format(n, '032b')
        arr=[]
        for i in nbin:
            arr.append(i)

        result=arr[::-1]
        fresult="".join(result)
        return int(fresult,2)
