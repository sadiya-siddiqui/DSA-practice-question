##Q1
# def my_sqrt(n):
#     left=0
#     right=n
#     result=0
#     while left<=right:
#         mid=(left+right)//2
#         if mid*mid==n:
#             return mid
#         elif mid*mid<n:
#             result=mid
#             left=mid+1
#         else:
            
#             right=mid-1
#     return result
# print(my_sqrt(4))    # 2
# print(my_sqrt(8))    # 2
# print(my_sqrt(0))    # 0
# print(my_sqrt(1))    # 1
# print(my_sqrt(9))    # 3

##Q2
def is_perfect_square(nums):
    left=1
    right=nums
    while left<=right:
        mid=(left+right)//2
        if mid*mid==nums:
            return True
        elif mid*mid<nums:
            left=mid+1
        else:
            right=mid-1
    return False
print(is_perfect_square(16))    # True
print(is_perfect_square(14))    # False
print(is_perfect_square(1))     # True
print(is_perfect_square(9))     # True
print(is_perfect_square(25))    # True