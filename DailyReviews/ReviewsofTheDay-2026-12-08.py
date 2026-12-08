# Number 1: Time Based Key Value Store
# Design a time-based key-value data structure that can store multiple values for the same key at different time stamps and retrieve the key's value at a certain timestamp.
# Implement the `TimeMap` class:
# - `TimeMap()` Initializes the object of the data structure.
# - `void set(String key, String value, int timestamp)` Stores the key `key` with the value `value` at the given time `timestamp`.
# - `String get(String key, int timestamp)` Returns a value such that `set` was called previously, 
# with `timestamp_prev <= timestamp`. If there are multiple such values,
#  it returns the value associated with the largest `timestamp_prev`. 
# If there are no values, it returns `""`.

class Timestamp:
    def __init__(self):
        self.store = {}

    def set(self,value,key,timestamp):
        if key not in self.store:
            self.store[key] = []
        self.store[key].append([value,timestamp])


    def get(self,key,timestamp):

        values = self.store.get(key,[])
        l,r = 0,len(values) - 1
        result = ""

        while l <= r:
            mid = (l + r) // 2

            if timestamp >= values[mid][1]:
                result = values[mid][0]
                l = mid + 1

            else:
                r = mid - 1

        return result 


# Number 2: Koko Eating Bananas
# Koko loves to eat bananas. There are `n` piles of bananas, the `ith` pile has `piles[i]` bananas. The guards have gone and will come back in `h` hours.
# Koko can decide her bananas-per-hour eating speed of `k`. Each hour, she chooses some pile of bananas and eats `k` bananas from that pile. If the pile has less than `k` bananas, she eats all of them instead and will not eat any more bananas during this hour.
# Koko likes to eat slowly but still wants to finish eating all the bananas before the guards return.
# Return *the minimum integer* `k` *such that she can eat all the bananas within* `h` *hours*.

import math
def koko(self,piles,h):
    l,r = 1, max(piles)
    result = float("-inf")

    while l <= r:
        k = (l + r) // 2

        hours = 0
        for x in piles:
            hours += math.ceil(float(x)/k)

        if hours <= h:
            result = min(result, k)
            r = k - 1

        else:
            l = k + 1

    return result

# Number 3: Container with Most Water
# You are given an integer array `height` of length `n`. There are `n` vertical lines drawn such that the two endpoints of the `ith` line are `(i, 0)` and `(i, height[i])`.
# Find two lines that together with the x-axis form a container, such that the container contains the most water.
# Return *the maximum amount of water a container can store*.
# **Notice** that you may not slant the container.

def containerWithMostWater(heights):
    l,r = 0,len(heights)
    result = 0

    while l < r:
        area = min(heights[l],heights[r]) * (r - l)
        result = max(result,area)

        if heights[l] < heights[r]:
            l += 1
        else:
            r -= 1

    return result 

# Number 4: Encode and Decode String
# Design an algorithm to encode a list of strings to a string. 
# The encoded string is then sent over the network 
# and is decoded back to the original list of strings.

def encode(strings):
    result = ""

    for x in strings:
        result += len(x) + "*" + x

    return result

def decode(string):
    result = []
    i = 0

    while i < len(string):
        j = i

        while string[j] != "*":
            j += 1

        length = int(string[i:j])

        i = j + 1
        j = i + length
        result.append(string[i:j])

        i = j

    return result

# Number 5: Top K Frequent Elements 
# Given an integer array nums and an integer k, 
# return the k most frequent elements. You may return the answer in any order.

import heapq
def topKFreq(nums,k):
    heap = []
    result = []
    hashmap = {}

    for x in nums:
        hashmap[x] = 1 + hashmap.get(x,0)

    for x in hashmap.keys():
        heapq.heappush(heap,hashmap[x],x)

        if len(heap) > k:
            heapq.heappop(heap)

    for x in range(k):
        result.append(heapq.heappop(heap)[1])

    return result

# Number 6: Binary Tree Level Order Traversal
# Given the root of a binary tree, return the level order traversal of its nodes' values. 
# (i.e., from left to right, level by level).

from collections import deque
class TreeNode:
    def __init__(self,right,left,val):
        self.right = right
        self.left = left
        self.val = val


    def BSTLevelOrder(sef,root):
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

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            if level:
                result.append(level)

        return result

# Number 7: Maximum Subarray
# Given an integer array nums, find the subarray with the largest sum, and return its sum.

def maxSub(nums):
    result = nums[0]    
    count = 0

    for x in nums:
        if count < 0:
            count = 0

        count += x

        result = max(result, count)

    return result 

# Number 8: Best Time to Buy and Sell Stock
# You are given an array `prices` where `prices[i]` is the price of a given stock on the `ith` day.
# You want to maximize your profit by choosing a **single day** to buy one stock and choosing a **different day in the future** to sell that stock.
# Return *the maximum profit you can achieve from this transaction*. If you cannot achieve any profit, return `0`.

def bestTime(prices):
    l,r = 0,1
    result = 0

    while r < len(prices):
        
        if prices[l] < prices[r]:
            profit = prices[r] - prices[l]
            result = max(result, profit)
        else:
            l = r

        r += 1

    return result

# Number 9: Median of 2 Sorted Arrays
# Given two sorted arrays nums1 and nums2 of size m and n respectively, 
# return the median of the two sorted arrays.
# The overall run time complexity should be O(log (m+n)).

def median(nums1,nums2):
    A,B = nums1,nums2
    total = len(A) + len(B)
    half = total // 2

    if len(B) < len(A):
        A,B = B,A

    l,r = 0, len(A) - 1


    while True:
        i = (l + r) //2
        j = half - i - 2

        Aleft = A[i] if i >= 0 else float("-inf")
        Aright = A[i + 1] if (i + 1) < len(A) else float("inf")
        Bleft = B[j] if j >= 0 else float ("-inf")
        Bright = B[j + 1] if (j + 1) < len(B) else float("inf")

        if Aleft <= Bright and Bleft <= Aright:
            if total % 2:
                return min(Aright,Bright)
            else:
                return (min(Aright,Bright) + max(Aleft,Bleft)) / 2

        elif Aleft > Bright:
            r = i - 1

        else:
            l = i + 1

# Number 10: Daily Temperatures
# Given an array of integers temperatures represents the daily temperatures, 
# return an array answer such that answer[i] is the number of days you have to wait after the ith
#  day to get a warmer temperature. If there is no future day for which this is possible,
#  keep answer[i] == 0 instead.
def dailyTemps(temperatures):
    result = [0] * len(temperatures)
    stack = []


    for x in range(len(temperatures)):
        while stack and temperatures[stack[-1]] < temperatures[x]:
            index = stack.pop()
            result[x] = x - index
        stack.append(x)


    return result

# Numebr 11: Longest Consecutive Sequence
# Given an unsorted array of integers `nums`, return *the length of the longest consecutive elements sequence.*
# You must write an algorithm that runs in `O(n)` time.

def longestConsecutive(nums):
    numsSet = set(nums)
    result = 0


    for x in numsSet:
        if x + 1 not in numsSet:
            length = 1

            while x + length in numsSet:
                length += 1

        result = max(result, length)

    return result
