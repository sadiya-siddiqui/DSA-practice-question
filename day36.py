# def bubble_sort(nums):
#     n=len(nums)
#     for i in range (n):
#         for j in range (n-1-i):
#             if nums[j]>nums[j+1]:
#                 nums[j],nums[j+1]=nums[j+1],nums[j]
#     return nums
# print(bubble_sort([5, 2, 9, 1, 3]))    # [1, 2, 3, 5, 9]
# print(bubble_sort([1, 2, 3]))          # [1, 2, 3]
# print(bubble_sort([3, 2, 1]))          # [1, 2, 3]
# print(bubble_sort([5]))                # [5]

##q2
def selection_sort(nums):
    n=len(nums)
    for i in range (n):
        mid_index=i
        for j in range(i+1,n):
            if nums[j]<nums[mid_index]:
                mid_index=j
        nums[i],nums[mid_index]=nums[mid_index],nums[i]
    return nums
print(selection_sort([5, 2, 9, 1, 3]))    # [1, 2, 3, 5, 9]
print(selection_sort([1, 2, 3]))          # [1, 2, 3]
print(selection_sort([3, 2, 1]))          # [1, 2, 3]
print(selection_sort([5]))                # [5]


