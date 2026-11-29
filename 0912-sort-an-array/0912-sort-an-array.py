class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        def mergesort(arr:list[int]) -> list[int] :
            if len(arr) <= 1:
                return arr
            mid = len(arr)// 2 
        
            l = mergesort(arr[:mid])
            r = mergesort(arr[mid:])
            return merge(l,r)
        
        
        def merge(l:list[int],r:list[int])-> list[int]:
            i = j = 0 
            res = []
            
            while i < len(l) and j <len(r):
                if l[i] <= r[j] :
                    res.append(l[i])
                    i+=1
                else:
                    res.append(r[j])
                    j+=1
                    
            while i < len(l) :
                res.append(l[i])
                i+=1
            while j < len(r) :
                res.append(r[j])
                j+=1
                
            return res 

        return mergesort(nums)

#Time complexity : O(n log n), each recursive calls cuts the array in half, and at each level of the recursion tree, O(n) work is done, hence n log n

#Space complexity : O(n), due to temporary list 'res', also O(log n) due to log n frames on the recursion but n precedes log n, hence O(n).
        
        