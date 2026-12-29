class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i in range(len(nums)):
            if i!=0 and nums[i]==nums[i-1]:
                continue
            if nums[i]>0:
                break
            l,r = i+1,len(nums)-1
            print(i,l,r)
            while l<r:
                # print(nums[i],nums[l],nums[r])
                # if (nums[i]+nums[l]+nums[r])==0:
                    # res.append([nums[i],nums[l],nums[r]])
                    # l+=1
                    # r-=1
                # elif

                match (nums[i]+nums[l]+nums[r]):
                    case 0:
                        res.append([nums[i],nums[l],nums[r]])
                        l+=1
                        r-=1
                        while l<len(nums) and nums[l]==nums[l-1]:
                            l+=1 
                        while r>l and nums[r]==nums[r+1]:
                            r-=1                                                   
                    case x if x<0:
                        l+=1
                        while l<len(nums) and nums[l]==nums[l-1]:
                            l+=1
                    case x if x>0:
                        r-=1
                        while r>l and nums[r]==nums[r+1]:
                            r-=1
                        


            
        return res