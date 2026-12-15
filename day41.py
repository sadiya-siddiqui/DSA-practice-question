# #Q1
# def factorial(num):
#     #base case
#     if num==0 or num==1:
#         return 1
#     else:
#             return num*factorial(num-1)
# print(factorial(5))    # 120
# print(factorial(0))    # 1
# print(factorial(1))    # 1
# print(factorial(3))    # 6

# #Q2
# def fib(n):
    
#     #base case
#     if n==0:
#         return 0
#     elif n==1:
#         return 1
#     else:
#         return fib(n-1)+fib(n-2)
# print(fib(0))    # 0
# print(fib(1))    # 1
# print(fib(5))    # 5
# print(fib(7))    # 13

# ##Q3
# def array_sum(nums,n):
#     #base case
#     if n==0:
#         return 0
#     else:
#         return nums[n-1]+array_sum(nums,n-1)
# print(array_sum([1, 2, 3, 4, 5], 5))    # 15
# print(array_sum([10], 1))                # 10
# print(array_sum([], 0))                  # 0