# Number 1: Largest Rectangle in Histogram
# Given an array of integers heights representing the  
# histogram's bar height where the width of each bar is 1, 
# return the area of the largest rectangle in the histogram.

def largestRectangle(heights):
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

# Number 2: Valid Parentheses
# Given a string `s` containing just the characters `'('`, `')'`, `'{'`, `'}'`, `'['` and `']'`, determine if the input string is valid.
# An input string is valid if:
# 1. Open brackets must be closed by the same type of brackets.
# 2. Open brackets must be closed in the correct order.
# 3. Every close bracket has a corresponding open bracket of the same type.

def isValidParentheses(self,s):
    
    hashmap = {"]":"[","}":"{",")":"("}
    stack = []

    for x in s:
        if s in hashmap:
            if stack and hashmap[s] == stack[-1]:
                stack.pop()

            else:
                return False

        else:
            stack.append(x)

    if stack:
        return False

    return True

# Number 3: Product of Array Except Itself
# Given an integer array nums, return an array answer such that answer[i] is equal to the product of all the elements of nums except nums[i].
# The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.
# You must write an algorithm that runs in O(n) time and without using the division operation.

def productOfArray(self,nums):
    
    result = [1] * len(nums)

    prefix = 1

    for x in range(len(nums)):
        result[x] = prefix
        prefix *= nums[x]

    postfix = 1
    for x in range(len(nums) - 1, -1 , -1):
        result[x] *= postfix
        postfix *= nums[x]

    return result

# Number 4: Validate BST
# Given the `root` of a binary tree, *determine if it is a valid binary search tree (BST)*.
# A **valid BST** is defined as follows:
# - The left  of a node contains only nodes with keys **strictly less than** the node's key.
#     subtree
# - The right subtree of a node contains only nodes with keys **strictly greater than** the node's key.
# - Both the left and right subtrees must also be binary search trees.


from collections import deque
class TreeNode:
    def __init__(self,val,left,right):
        self.right = right
        self.left = left
        self.val = val


    def validate(root):
        
        q = deque()

        if not root:
            return True
        q.append([root,float("-inf"),float("inf")])

        while q:
            node,leftBound,rightBound = q.popleft()

            if not (leftBound < node.val < rightBound):
                return False

            if node.left:
                q.append([node.left,node.val,rightBound])

            if node.right:
                q.append([node.right,leftBound,node.val])

        return True

# Number 5: BST Right Side View
# Given the root of a binary tree, imagine yourself standing on the right side of it, 
# return the values of the nodes you can see ordered from top to bottom.

from collections import deque
class TreeNode:
    def __init__(self,right,left,val):
        self.right = right
        self.left = left
        self.val = val

    def BSTRightside(self,root):
        q = deque()
        result = []
        q.append(root)

        while q:
            qLen = len(q)
            rightSide = None

            for x in range(qLen):
                node = q.popleft()

                if node:
                    rightSide = node

                    q.append(node.left)
                    q.append(node.right)

            if rightSide:
                result.append(rightSide.val)

        return result


# Number 6: Jump Game
# You are given an integer array `nums`. You are initially positioned at the array's **first index**, and each element in the array represents your maximum jump length at that position.
# Return `true` *if you can reach the last index, or* `false` *otherwise*.

def jumpGame(nums):
    
    goal = len(nums) - 1

    for x in range(len(nums) -2 , -1 , -1):
        if x + nums[x] >= goal:
            goal = x

    if goal == 0:
        return True

    return False

# Number 7: Longest Repeating Character Replacement
# You are given a string `s` and an integer `k`. You can choose any character of the string and change it to any other uppercase English character. You can perform this operation at most `k` times.
# Return *the length of the longest substring containing the same letter you can get after performing the above operations*.

def longestRepeating(s,k):
    hashmap = {}
    result = 0
    l = 0 

    for r in range(len(s)):
        hashmap[s[r]] = 1 + hashmap.get(s[r], 0)

        while abs(max(hashmap.values()) - (r - l + 1)) > k:
            hashmap[s[l]] -= 1
            l += 1

        result = max(result, r - l + 1)


    return result

# Number 8: Longest Substring without Repeating Characters
# Given a string s, find the length of the longest substring without duplicate characters.
def longestSubstring(self,s):
    charSet = set()
    result = 0
    l = 0

    for r in range(len(s)):
        while s[l] in charSet:
            charSet.remove(s[l])
            l += 1

        charSet.add(s[r])

        result = max(result, r - l + 1)

    return result

