# ##Q1

# def merge_sort(nums):
#   if len(nums)<=1:
#     return nums
#   mid=len(nums)//2
#   left=merge_sort(nums[:mid])
#   right=merge_sort(nums[mid:])
#   return merge(left,right)

# def merge(left,right):
#      result=[]
#      i=0
#      j=0
#      while i<len(left) and j<len(right):
#         if left[i]<=right[j]:
#             result.append(left[i])
#             i+=1
#         else:
#             result.append(right[j])
#             j+=1
#      result.extend(left[i:])
#      result.extend(right[j:])
#      return result
# print(merge_sort([5, 2, 9, 1, 3]))    # [1, 2, 3, 5, 9]
# print(merge_sort([1, 2, 3]))          # [1, 2, 3]
# print(merge_sort([3, 2, 1]))          # [1, 2, 3]
# print(merge_sort([5]))                # [5]
# print(merge_sort([]))                 # []

##Q2 
# def quick_sort(nums):
#     ##base condition
#     if len(nums) <= 1:
#         return nums
#     ##pivot choose
#     pivot = nums[0]
#     ##partition
#     left = 1
#     right = len(nums) - 1
    
#     while left <= right:
#         if nums[left] < pivot:
#             left += 1
#         elif nums[right] > pivot:
#             right -= 1
#         else:
#             nums[left], nums[right] = nums[right], nums[left]
#             left += 1
#             right -= 1
# ##pivot shi jagha dalo
#     nums[0],nums[right]=nums[right],nums[0]
#     left_part=quick_sort(nums[:right])
#     right_part=quick_sort(nums[right+1 :])
#     return left_part+[nums[right]]+right_part

# print(quick_sort([5, 2, 9, 1, 3]))    # [1, 2, 3, 5, 9]
# print(quick_sort([1, 2, 3]))          # [1, 2, 3]
# print(quick_sort([3, 2, 1]))          # [1, 2, 3]
# print(quick_sort([5]))                # [5]

##q2 type 2nd by simple approach and short 
def quick_sort(nums):
    if len(nums)<=1:
        return nums
    pivot=nums[0]
    left=[i for i in nums[1:] if i<pivot]
    right=[i for i in nums[1:] if i>=pivot]
    return quick_sort(left)+[pivot]+quick_sort(right)
print(quick_sort([5, 2, 9, 1, 3]))    # [1, 2, 3, 5, 9]
print(quick_sort([1, 2, 3]))          # [1, 2, 3]
print(quick_sort([3, 2, 1]))          # [1, 2, 3]
print(quick_sort([5]))                # [5]
print(quick_sort([]))                 # []