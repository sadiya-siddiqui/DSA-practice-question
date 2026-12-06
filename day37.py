# ##Q1
# def insertion_sort(nums):
#     n=len(nums)
#     for i in range(1,n):
#         key=nums[i]
#         j=i-1
#         while j>=0 and nums[j]>key:
#             nums[j+1]=nums[j]
#             j=j-1
#         nums[j+1]=key
#     return nums
# print(insertion_sort([5, 2, 9, 1, 3]))    # [1, 2, 3, 5, 9]
# print(insertion_sort([1, 2, 3]))          # [1, 2, 3]
# print(insertion_sort([3, 2, 1]))          # [1, 2, 3]
# print(insertion_sort([5]))                # [5]


# #linked list example
# class Node:
#     def __init__(self,value):
#         self.value=value
#         self.next=None
# head=Node(10)
# head.next=Node(20)
# head.next.next=Node(30)
# head.next.next.next=Node(40)
# head.next.next.next.next=Node(50)
# current=head
# while current:
#     print(current.value)
#     current=current.next

##q2 linked list insertion             not completed 
# class Node:
#     def __init__(self,value):
#         self.value=value
#         self.next=None
# head = Node(4)
# head.next = Node(2)
# head.next.next = Node(1)
# head.next.next.next = Node(3)
# current=head
# while current :
#     print(current.value)
#     current=current.next
# def insertion_sort_list(nums):
#     sorted_head=None
#     current=head
#     while current is not None:
#         if sorted_head is None:
#             sorted_head=current
#             sorted_head.next=None
#         elif current.value<sorted_head.value:
#             current.head=sorted_head
#             sorted_head=current
#         else:
#             prev=sorted_head
#             while prev.next is not None

#     return nums
    