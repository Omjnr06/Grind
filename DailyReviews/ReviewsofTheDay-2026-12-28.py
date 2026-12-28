# Number 1: Remove Nth Node from End of List
# Given the head of a linked list, remove the nth node from the end of the list and return its head.
class Node:
    def __init__(self,next,val):
        self.next = next
        self.val = val

    def remove(head,n):
        dummy = Node(0,head)
        slow,fast = dummy,head

        while fast and n > 0:
            fast = fast.next
            n -= 1

        while fast:
            fast = fast.next
            slow = slow.next

        slow.next = slow.next.next

        return dummy.next

# Number 2: Reorder List
# You are given the head of a singly linked-list. The list can be represented as:
# L0 → L1 → … → Ln - 1 → Ln
# Reorder the list to be on the following form:
# L0 → Ln → L1 → Ln - 1 → L2 → Ln - 2 → …
# You may not modify the values in the list's nodes. Only nodes themselves may be changed.

class Node:
    def __init__(self,next,val):
        self.next = next
        self.val = val

    def reorder(head):
        slow,fast = head,head.next

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next.next

        secondHalf = slow.next
        prev = None

        while secondHalf:
            temp = secondHalf.next
            secondHalf.next = prev
            prev = secondHalf
            secondHalf = temp

        secondHalf = prev
        firstHalf = head

        while secondHalf:
            temp1,temp2 = firstHalf.next,secondHalf.next
            firstHalf.next = secondHalf
            secondHalf.next = temp1
            firstHalf = temp1
            secondHalf = temp2

# Number 3: Merge Two Sorted Lists
# You are given the heads of two sorted linked lists list1 and list2.
# Merge the two lists into one sorted list. The list should be made by splicing together the nodes of the first two lists.
# Return the head of the merged linked list.

class Node:
    def __init__(self,next,val):
        self.val = val
        self.next = next

    def merge(list1,list2):
        dummy = Node(0)
        current = dummy

        while list1 and list2:

            if list1.val < list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next

            current = current.next

        if list1:
            current.next = list1

        elif list2:
            current.next = list2

        return dummy.next

# Number 4: Search in Rotated Sorted Array
# There is an integer array nums sorted in ascending order (with distinct values).
# Prior to being passed to your function, nums is possibly left rotated at an unknown index k (1 <= k < nums.length) such that the resulting array is [nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]] (0-indexed). For example, [0,1,2,4,5,6,7] might be left rotated by 3 indices and become [4,5,6,7,0,1,2].
# Given the array nums after the possible rotation and an integer target, return the index of target if it is in nums, or -1 if it is not in nums.
# You must write an algorithm with O(log n) runtime complexity.

def searchInRotatedSorted(nums,target):
    l,r = 0, len(nums) - 1 

    while l <= r:
        mid = (l + r) // 2

        if nums[mid] == target:
            return mid

        if nums[mid] >= nums[l]:
            if target > nums[mid] or target < nums[l]:
                l = mid + 1
            else:
                r = mid - 1

        else:
            if target < nums[mid] or target > nums[r]:
                r = mid - 1
            else:
                l = mid + 1

    return -1

# Number 5: Binary Search
# Given an array of integers `nums` which is sorted in ascending order, and an integer `target`, 
# write a function to search `target` in `nums`. If `target` exists, then return its index. Otherwise, return `-1`.
# You must write an algorithm with `O(log n)` runtime complexity.

def binarySearch(nums,target):
    l,r = 0,len(nums) - 1

    while l <= r:
        mid = ((r-l) + l) // 2

        if nums[mid] > target:
            l = mid + 1

        elif nums[mid] < target:
             r = mid - 1

        else:
            return mid

    return - 1

# Number 6: Threesum
# Given an integer array nums, return all the triplets [nums[i],
#  nums[j], nums[k]] such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.
# Notice that the solution set must not contain duplicate triplets.

def threeSum(nums):
    nums.sort()
    result = []

    for x in range(len(nums)):
        if x > 0 and nums[x] == nums[x - 1]:
            continue

        l = x + 1
        r = len(nums) - 1

        while l < r:
            value = nums[x] + nums[l] + nums[r]

            if value < 0:
                l += 1

            elif value > 0:
                r -= 1

            else:
                result.append([nums[x],nums[l],nums[r]])
                l += 1

                while (l < r) and nums[l] == nums[l-1]:
                    l += 1

        return result

# Number 7: Two Sum II: Input Array is Sorted
# Given a 1-indexed array of integers numbers that is already sorted in non-decreasing order, find two numbers such that they add up to a specific target number. Let these two numbers be numbers[index1] and numbers[index2] where 1 <= index1 < index2 <= numbers.length.
# Return the indices of the two numbers index1 and index2, each incremented by one, as an integer array [index1, index2] of length 2.
# The tests are generated such that there is exactly one solution. You may not use the same element twice.
# Your solution must use only constant extra space.

def twoSumII(nums,target):
    l,r = 0, len(nums) -1

    while l < r:
        value = nums[l] + nums[r]

        if value > target:
            r -= 1
        elif value < target:
            l += 1
        else:
            return [l + 1,r + 1]

    return -1

# Number 8: Two Sum
# Given an array and a target return the indices of the two numbers such that they add up to target

def twoSum(nums,target):
    hashmap = {}

    for x in range(len(nums)):
        difference = target - nums[x]

        if difference in hashmap:
            return [hashmap[difference],x]
        else:
            hashmap[nums[x]] = x


# Number 9: Rotting Oranges
# You are given an `m x n` `grid` where each cell can have one of three values:
# - `0` representing an empty cell,
# - `1` representing a fresh orange, or
# - `2` representing a rotten orange.
# Every minute, any fresh orange that is **4-directionally adjacent** to a rotten orange becomes rotten.
# Return *the minimum number of minutes that must elapse until no cell has a fresh orange*. If *this is impossible, return* `-1`.

from collections import deque
def rottingOranges(grid):
    rows = len(grid)
    cols = len(grid[0])
    fresh, time = 0,0
    directions = [[1,0],[-1,0],[0,-1],[0,1]]
    q = deque()

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                fresh += 1
            elif grid[r][c] == 2:
                q.append([r,c])


    while fresh > 0 and q:
        qLen = len(q)
        for rottingOrange in range(qLen):
            row,col = q.popleft()

            for dr, dc in directions:
                if (row + dr) < 0 or (col + dc) < 0 or (row + dr) >= rows or (col + dc) >= cols:
                    continue

                if grid[row + dr][col + dc] != 1:
                    continue

                fresh -= 1
                grid[row + dr][col + dc] = 2
                q.append([row + dr,col + dc])
            

        time -= 1

    if fresh > 0:
        return - 1

    return time


# Number 10: Valid Sudoku
# Determine if a 9 x 9 Sudoku board is valid. Only the filled cells need to be validated according to the following rules:
# Each row must contain the digits 1-9 without repetition.
# Each column must contain the digits 1-9 without repetition.
# Each of the nine 3 x 3 sub-boxes of the grid must contain the digits 1-9 without repetition.
# Note:
# A Sudoku board (partially filled) could be valid but is not necessarily solvable.
# Only the filled cells need to be validated according to the mentioned rules.

from collections import defaultdict
def validSudoku(board):

    rows = defaultdict(set())
    cols = defaultdict(set())
    squares = defaultdict(set())

    for r in range(len(board)):
        for c in range(len(board[0])):

            if board[r][c] == ".":
                continue

            if board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in squares[(r//3,c//3)]:
                return False

            rows[r].add(board[r][c])
            cols[c].add(board[r][c])
            squares[(r//3,c//3)].add(board[r][c])


    return True