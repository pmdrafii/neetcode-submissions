# class Solution:
#     def twoSum(self, numbers: List[int], target: int) -> List[int]:
#         numbers.sort()
#         l,r=0,len(numbers)-1
#         while l<r:
#             sum=numbers[l]+numbers[r]
#             if sum>target:
#                 r=r-1
#             elif sum<target:
#                 l=l+1
#             else:
#                 res.append([numbers[l],numbers[r]])
                

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers) - 1
        
        while l < r:
            s = numbers[l] + numbers[r]
            
            if s > target:
                r -= 1
            elif s < target:
                l += 1
            else:
                return [l + 1, r + 1]
        