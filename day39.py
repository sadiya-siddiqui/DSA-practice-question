#                           advance question of binary search
# 
#  ##q1
# def search(nums,target):
    
#     left=0
#     right=len(nums)-1
#     while left<=right:
#         mid=(left+right)//2
#         if nums[mid]==target:
#             return mid
#         ##left part sorted
#         if nums[left]<=nums[mid]:
#             if nums[left]<=target<nums[mid]:
#                 right=mid-1
#             else:
#                 left=mid+1
#         ## right part sorted
#         else:
#             if nums[mid]<target <=nums[right]:
#                 left=mid+1
#             else:

#                 right=mid-1
#     return -1
# print(search([4,5,6,7,0,1,2], 0))    # 4
# print(search([4,5,6,7,0,1,2], 3))    # -1
# print(search([1], 0))                # -1
# print(search([1, 3], 3))             # 1

##Q2
# def find_min(nums):
#     left=0
#     right=len(nums)-1
#     while left<right:
#         mid=(left+right)//2
#         if nums[mid]>nums[right]:
#             left=mid+1
#         else:
#             right=mid
#     return nums[left]
# print(find_min([3,4,5,1,2]))          # 1
# print(find_min([4,5,6,7,0,1,2]))      # 0
# print(find_min([11,13,15,17]))        # 11
# print(find_min([2,1]))                # 1

##Q3
# def isBadVersion(version):
#     return version>=4
# def first_bad_version(n):
#     left=1
#     right=n
#     while left<right:
#         mid=(left+right)//2
#         if isBadVersion(mid)==True:
#             right=mid
#         else:
#             left=mid+1
#     return left
# # Assume isBadVersion(4) = True, baaki False
# print(first_bad_version(5))    # 4
# print(first_bad_version(1))    # 1

