# Number 1: Number of Islands
# Given an `m x n` 2D binary grid `grid` which represents a map of `'1'`s (land) and `'0'`s (water), return *the number of islands*.
# An **island** is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water.

def numberOfIslands(grid):
    
    seen = set()
    rows = len(grid)
    cols = len(grid[0])
    islands = 0

    def dfs(r,c):
        if r < 0 or c < 0 or r > rows or c > cols:
            return 0

        if grid[r][c] == "0" or (r,c) in seen:
            return 0

        seen.add((r,c))

        dfs(r + 1,c)
        dfs(r - 1,c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r,c)  not in seen:
                islands += 1
                dfs(r,c)

    return islands

# Number 2: Reverse Linked List
# Given the head of a singly linked list, reverse the list, and return the reversed list.
class Node:
    def __init__(self,next,val):
        self.next = next
        self.val = val

    def reverseLinkedList(head):
        current = head
        prev = None

        while current:
            temp = current.next
            current.next = prev
            prev = current
            current = temp

        return prev

# Number 3: RPN
# You are given an array of strings `tokens` that represents an arithmetic expression in a Reverse Polish Notation.
# Evaluate the expression. Return *an integer that represents the value of the expression*.
# **Note** that:
# - The valid operators are `'+'`, `'-'`, `'*'`, and `'/'`.
# - Each operand may be an integer or another expression.
# - The division between two integers always **truncates toward zero**.
# - There will not be any division by zero.
# - The input represents a valid arithmetic expression in a reverse polish notation.
# - The answer and all the intermediate calculations can be represented in a **32-bit** integer.

def RPN(tokens):
    stack = []
    for x in tokens:
        if x == "+":
            stack.append(stack.pop() + stack.pop())
        elif x == "-":
            a,b = stack.pop(), stack.pop()
            stack.append(b - a)
        elif x == "*":
            stack.append(stack.pop() * stack.pop())
        elif x == "/":
            a,b = stack.pop(), stack.pop()
            stack.append(int(float(b)/a))
        else:
            stack.append(int(x))

    return stack[0]


# Number 4: Validate BST
# Given the `root` of a binary tree, *determine if it is a valid binary search tree (BST)*.
# A **valid BST** is defined as follows:
# - The left  of a node contains only nodes with keys **strictly less than** the node's key.
#     subtree
# - The right subtree of a node contains only nodes with keys **strictly greater than** the node's key.
# - Both the left and right subtrees must also be binary search trees.

from collections import deque
class TreeNode:
    def __init__(self,left,right,val):
        self.left = left
        self.right = right
        self.val = val

    def validateBST(self,root):

        q = deque()

        if not root:
            return True
        
        q.append([root,float("-inf"),float("inf")])

        while q:
            node,leftBound,rightBound = q.popleft()

            if not (leftBound < node.val < rightBound):
                return False

            if node.left:
                q.append(node.left,leftBound,node.val)
            if node.right:
                q.append(node.right,node.val,rightBound)

        return True

# Number 5: BST Rightside View
# Given the root of a binary tree, imagine yourself standing on the right side of it, 
# return the values of the nodes you can see ordered from top to bottom.

class TreeNode:
    def __init__(self,left,right,val):
        self.val = val
        self.right = right
        self.left = left

    def rightSideView(root):

        if not root:
            return []
        
        result = []
        q = deque()
        q.append(root)

        while q:
            rightSide = None
            qLen = len(q)

            for x in range(qLen):
                node = q.popleft()

                if node:
                    rightSide = node

                    if node.right:
                        q.append(node.right)

                    if node.left:
                        q.append(node.left)

            if rightSide:
                result.append(rightSide.val)

        return result

# Number 6: Jump Game
# You are given an integer array `nums`. You are initially positioned at the array's **first index**, 
# and each element in the array represents your maximum jump length at that position.
# Return `true` *if you can reach the last index, or* `false` *otherwise*.

def jumpGame(nums):

    goal = len(nums) - 1 

    for x in range(len(nums) - 2, -1 , -1):
        if nums[x] + x >= goal:
            goal = x

    if goal == 0:
        return True

    return False

# Number 7: Longest Repeating Character Replacement
# You are given a string `s` and an integer `k`.
# You can choose any character of the string and change it to any other uppercase English character.
# You can perform this operation at most `k` times.
# Return *the length of the longest substring containing the same letter you can get after performing the above operations*.

def longestRepeatingCharacterReplacement(self,s,k):
    hashmap = {}
    l = 0
    result = 0

    for r in range(len(s)):
        
        hashmap[s[r]] = 1 + hashmap.get(s[r],0)
        
        while abs(max(hashmap.values()) - (r - l + 1)) > k:
            hashmap[s[l]] -= 1
            l += 1

        result = max(result,r - l + 1)

    return result

# Number 8: Longest Substring without Repeating Characters
# Given a string s, find the length of the longest substring without duplicate characters.

def longestSubstring(s):
    l = 0
    seen = set()
    result = 0

    for r in range(len(s)):
        while s[r] in seen:
            seen.remove(s[l])
            l += 1

        seen.add(s[r])

        result = max(result, r - l + 1)

    return result

# Number 9: Longest Rectangle in Histogram
# Given an array of integers heights representing the  histogram's bar height where the 
# width of each bar is 1, return the area of the largest rectangle in the histogram.

def longestRectangle(heights):
    stack = []
    result = 0

    for x in range(len(heights)):
        start = x 

        while stack and stack[x][1] > heights[x]:
            index,height = stack.pop()
            result = max(result, height * (x - index))
            start = index

        stack.append(start,heights[x])

    for i,h in stack:
        result = max(result, h * (len(stack) - i))


    return result

# Number 10: Valid Parentheses
# Given a string `s` containing just the characters `'('`, `')'`, `'{'`, `'}'`, `'['` and `']'`, determine if the input string is valid.
# An input string is valid if:
# 1. Open brackets must be closed by the same type of brackets.
# 2. Open brackets must be closed in the correct order.
# 3. Every close bracket has a corresponding open bracket of the same type.

def validParentheses(s):

    hashmap = {")":"(","}":"{","]":"["}
    stack = []

    for x in s:
        if x in hashmap:
            if stack and stack[-1] == hashmap[x]:
                stack.pop()

            else:
                return False

        else:
            stack.append(x)

    if len(stack) > 0:
        return False

    return True

# Number 11: Product of Array Except Self
# Given an integer array nums, return an array answer such that answer[i] is equal to the product of all the elements of nums except nums[i].
# The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.
# You must write an algorithm that runs in O(n) time and without using the division operation.

def productOfArray(nums):
    result = [1] * len(nums)

    prefix = 0
    for x in range(len(nums)):
        result[x] = prefix
        prefix *= nums[x]

    postfix = 0
    for x in range(len(nums) -1, -1 , -1):
        result[x] *= postfix
        postfix *= nums[x]

    return result 

