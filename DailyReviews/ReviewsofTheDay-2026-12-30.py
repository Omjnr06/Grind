# Number 1: Binary Tree Level Order Traversal
# Given the root of a binary tree, return the level order traversal of its nodes' values. 
# (i.e., from left to right, level by level).

from collections import deque
class Treenode:
    def __init__(self,left,val,right):
        self.val = val
        self.left = left
        self.right = right


    def BSTLevelOrder(self,root):
        q = deque()
        result = []
        q.append(root)

        while q:
            qLen = len(q)
            level = []

            for x in range(qLen):
                node = q.popleft()

                if node:
                    level.append(node.val)

                    if node.right:
                        q.append(node.right)

                    if node.left:
                        q.append(node.left)

            if level:
                result.append(level)

        return result

# Number 2: Median of 2 Sorted Arrays
# Given two sorted arrays nums1 and nums2 of size m and n respectively, return the median of the two sorted arrays.
# The overall run time complexity should be O(log (m+n)).
# Example 1:
# Input: nums1 = [1,3], nums2 = [2]
# Output: 2.00000
# Explanation: merged array = [1,2,3] and median is 2.
# Example 2:
# Input: nums1 = [1,2], nums2 = [3,4]
# Output: 2.50000
# Explanation: merged array = [1,2,3,4] and median is (2 + 3) / 2 = 2.5.

def medianOf2Sorted(nums1,nums2):
    A,B = nums1,nums2
    total = len(nums2) + len(nums1)
    half = total // 2

    if len (B) < len(A):
        A,B = B,A

    l,r = 0,len(A) - 1

    while True:
        i = (l + r) // 2
        j = half - i - 2

        Aleft = A[i] if i > 0 else float("-inf")
        Aright = A[i + 1] if (i + 1) < len(A) else float("inf")
        Bleft = B[j] if j > 0 else float("-inf")
        Bright = B[j + 1] if (j + 1) < len(B) else float("inf")

        if Aleft <= Bright and Bleft <= Aright:
            if total % 2:
                return min(Aright,Bright)
            else:
                return (min(Aright,Bright) + max(Aleft,Bleft) ) / 2
        elif Aleft > Bright:
            r = i - 1
        else:
            l = i + 1

# Number 3: Time Based Key Value Store
# Design a time-based key-value data structure that can store multiple values for the same key at different time stamps and retrieve the key's value at a certain timestamp.
# Implement the `TimeMap` class:
# - `TimeMap()` Initializes the object of the data structure.
# - `void set(String key, String value, int timestamp)` Stores the key `key` with the value `value` at the given time `timestamp`.
# - `String get(String key, int timestamp)` Returns a value such that `set` was called previously, with `timestamp_prev <= timestamp`. If there are multiple such values, it returns the value associated with the largest `timestamp_prev`. If there are no values, it returns `""`.Design a time-based key-value data structure that can store multiple values for the same key at different time stamps and retrieve the key's value at a certain timestamp.
# Implement the `TimeMap` class:
# - `TimeMap()` Initializes the object of the data structure.
# - `void set(String key, String value, int timestamp)` Stores the key `key` with the value `value` at the given time `timestamp`.
# - `String get(String key, int timestamp)` Returns a value such that `set` was called previously, with `timestamp_prev <= timestamp`. If there are multiple such values, it returns the value associated with the largest `timestamp_prev`. If there are no values, it returns `""`.

class Timestamp:
    def __init__(self):
        self.store = {}

    def set(self: 'Timestamp', key: str, value: str, timestamp: int):

        if key not in self.store:
            self.store[key] = []

        self.store[key].append(value,timestamp)

    def get(self: 'Timestamp', key: int, timestamp: int):

        values = self.store.get(key,[])
        result = ""
        l,r = 0, len(values) - 1

        while l <= r:
            mid = (l + r) // 2

            if values[mid][1] <= timestamp:
                result = values[mid][0]
                l = mid + 1

            else:
                r = mid - 1

        return result

# Number 4: Koko Eating Bananas
# Koko loves to eat bananas. There are `n` piles of bananas, the `ith` pile has `piles[i]` bananas. The guards have gone and will come back in `h` hours.
# Koko can decide her bananas-per-hour eating speed of `k`. Each hour, she chooses some pile of bananas and eats `k` bananas from that pile. If the pile has less than `k` bananas, she eats all of them instead and will not eat any more bananas during this hour.
# Koko likes to eat slowly but still wants to finish eating all the bananas before the guards return.
# Return *the minimum integer* `k` *such that she can eat all the bananas within* `h` *hours*.

import math
def kokoEating(piles,h):
    
    l,r = 1, max(piles)
    result = l

    while l <= r:
        
        mid = (l + r) // 2
        hours = 0

        for x in piles:
            hours += math.ceil(float(x)/mid)

        if hours <= h:
            result = min(result,mid)
            r = mid - 1

        else:
            l = mid + 1

    return result

# Number 5: Daily Temperatures
# Given an array of integers temperatures represents the daily temperatures, 
# return an array answer such that answer[i] is the number of days you have to wait after the 
# ith day to get a warmer temperature. If there is no future day for which this is possible,
#  keep answer[i] == 0 instead.

def dailyTemps(temperatures):
    result = [0] * len(temperatures)
    stack = []

    for x in range(len(temperatures)):
        while stack and temperatures[stack[-1]] < temperatures[x]:
            index = stack.pop()
            result[x] = x - index

        stack.append(index)

    return result

# Number 6: Encode and Decode Strings
# Design an algorithm to encode a list of strings to a string. 
# The encoded string is then sent over the network and is decoded back to the 
# original list of strings.

def encode(strings: list[str]) -> str:
    result = ""

    for x in strings:
        result += len(x) + "*" + x

    return result

def decode(string: str) -> list[str]:
    result = []
    i = 0

    while i < len(string):
        j = i

        while string[j] != "*":
            j += 1

        length = string[i:j]
        i = j + 1
        j = i + length

        result.append(string[i:j])

        i = j

    return result

# Number 7: Top K Frequent Elements
# Given an integer array nums and an integer k, return the k most frequent elements.
#  You may return the answer in any order.
import heapq
def topkFreq(nums,k):
    hashmap = {}
    result = []
    heap = []

    for x in nums:
        hashmap[x] = 1 + hashmap.get(x,0)

    for x in hashmap.keys():
        heapq.heappush(heap, hashmap[x],x)

        if len(heap) > k:
            heapq.heappop(heap)

    for x in range(k):
        result.append(heapq.heappop(heap)[1])

    return result

# Number 8: Max Depth of Tree
# Given the `root` of a binary tree, return *its maximum depth*.
# A binary tree's **maximum depth** is the number of nodes along the 
# longest path from the root node down to the farthest leaf node.

class Treenode:
    def __init__(self,val,left,right):
        self.val = val
        self.right = right
        self.left = left

    def maxDepth(self,root):
        if not root:
            return 0

        return 1 + max(self.maxDepth(root.left),self.maxDepth(root.right))

# Number 9: Min Stack
# Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.
# Implement the MinStack class:
# MinStack() initializes the stack object.
# void push(int value) pushes the element value onto the stack.
# void pop() removes the element on the top of the stack.
# int top() gets the top element of the stack.
# int getMin() retrieves the minimum element in the stack.
# You must implement a solution with O(1) time complexity for each function.

class minStack:
    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self,value):
        
        self.stack.append(value)

        if self.minStack:
            value = min(value,self.minStack[-1])

        else:
            value = value

        self.minStack.append(value)

    def pop(self):
        self.stack.pop()
        self.minStack.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.minStack[-1]

# Number 10: Contains Duplicates
# Given an integer array nums return true if any value appears at least twice in the array, 
# and return false otherwise

def containsDuplicates(nums):
    return len(nums) != len(set(nums))

# Number 11: Group Anagrams
# Given an array of strings, group all the anagrams together. 
# The answer can be returned in any order

def groupAnagrams(strings):
    hashmap = {}

    for x in range(len(strings)):
        key = "".join(sorted(strings[x]))
        if key not in hashmap:
            hashmap[key] = [strings[x]]

        else:
            hashmap[key].append(strings[x])

    return list(hashmap.values())


# Number 12: Valid Anagram
# Given two strings s and t, return true if t is an anagram of s, and return false otherwise
def validAnagram(self,s,t):

    if len(s) != len(t):
        return False

    return sorted(s) == sorted(t)
