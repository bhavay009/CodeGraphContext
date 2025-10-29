class Solution:
    def countPrimes(self, n: int) -> int:

        if n<=2:
            return 0
        max=n
        a=[True]*(n+1)
        a[0]=a[1]=False

        for i in range(2,int(n**0.5)+1):
            if a[i]==True:
                for j in range(i*i,n+1,i):
                    a[j]=False

        lst=[]            


        for i in range(n):
            if a[i]==True:
                lst.append(i)

        return len(lst)        
