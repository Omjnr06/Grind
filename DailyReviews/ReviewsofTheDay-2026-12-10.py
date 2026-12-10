# Number 1: Lowest Common Ancestor of a Binary Search Tree
# Given a binary search tree (BST), find the lowest common ancestor (LCA) node of two given nodes in the BST.
# According to the definition of LCA on Wikipedia: “The lowest common ancestor is defined between two nodes `p` and `q` as the lowest node in `T` that has both `p` and `q` as descendants (where we allow **a node to be a descendant of itself**).”

class TreeNode:
    def __init__(self,left,right,val):
        self.left = left
        self.right = right
        self.val = val


    def LCA(self,root,p,q):
        current = root

        while current:
            if current.val > p.val and current.val > q.val:
                current = current.left

            elif current.val < p.val and current.val < q.val:
                current = current.right

            else:
                return current

# Number 2: Balance BST
# Given a binary tree, determine if it is height-balanced.

class TreeNode:
    def __init__(self,left,right,val):
        self.left = left
        self.right = right
        self.val = val

    def balancedBST(self,root):
        def dfs(node):
            if not node:
                return [True,0]

            left,right = dfs(node.left),dfs(node.right)
            isBalanced = ((left[0] and right[0]) and (abs(left[1] - right[1]) <= 1))
            return [isBalanced, 1 + max(left[0],right[0])]

        return dfs(root)[0]

# Number 3: Diameter of a Binary Search Tree
# Given the `root` of a binary tree, return *the length of the **diameter** of the tree*.
# The **diameter** of a binary tree is the **length** of the longest path between any two nodes in a tree. This path may or may not pass through the `root`.
# The **length** of a path between two nodes is represented by the number of edges between them.

class TreeNode:
    def __init__(self,right,left,val):
        self.left = left
        self.right = right
        self.val = val


    def diameter(self,root):
        self.result = 0

        def dfs(node):
            if not node:
                return 0

            left,right = dfs(node.left), dfs(node.right)
            self.result = max(self.result,left + right)

            return 1 + max(left,right)

        dfs(root)
        return self.result

# Number 4: Trapping Rainwater
# Given n non-negative integers representing an elevation map where the width of each bar is 1, 
# compute how much water it can trap after raining.

def trappingRainwater(heights):
    l,r = 0,len(heights) - 1
    leftMax = heights[l]
    rightMax = heights[r]
    result = 0

    if not heights:
        return 0

    while l < r:
        if leftMax < rightMax:
            l += 1
            leftMax = max(leftMax,heights[l])
            result += leftMax - heights[l]

        else:
            r -= 1
            rightMax = max(rightMax,heights[r])
            result += rightMax - heights[r]

    return result


# Number 5: Find the Duplicate Number
# Given an array of integers `nums` containing `n + 1` integers where each integer is in the range `[1, n]` inclusive.
# There is only **one repeated number** in `nums`, return *this repeated number*.
# You must solve the problem **without** modifying the array `nums` and using only constant extra space.

def findDuplicate(nums):
    fast = 0
    slow = 0

    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]

        if fast == slow:
            break

    slow2 = 0

    while True:
        slow = nums[slow]
        slow2 = nums[slow2]

        if slow == slow2:
            return slow


    return -1

# Number 6: Find Minimum in Rotated Sorted Array
# Suppose an array of length `n` sorted in ascending order is **rotated** between `1` and `n` times. For example, the array `nums = [0,1,2,4,5,6,7]` might become:
# - `[4,5,6,7,0,1,2]` if it was rotated `4` times.
# - `[0,1,2,4,5,6,7]` if it was rotated `7` times.
# Notice that **rotating** an array `[a[0], a[1], a[2], ..., a[n-1]]` 1 time results in the array `[a[n-1], a[0], a[1], a[2], ..., a[n-2]]`.
# Given the sorted rotated array `nums` of **unique** elements, return *the minimum element of this array*.
# You must write an algorithm that runs in `O(log n) time`.

def findMinimumInRotated(nums):
    l,r = 0,len(nums) - 1
    result = nums[l]

    while l <= r:
        if nums[l] < nums[r]:
            result = min(result,nums[l])
            break

        mid = (l + r) // 2
        result = min(result,nums[mid])

        if nums[mid] >= nums[l]:
            l = mid + 1
        else:
            r = mid - 1

    return result

# Number 7: Valid Palindrome
# A phrase is a **palindrome** if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.
# Given a string `s`, return `true` *if it is a **palindrome**, or* `false` *otherwise*.

def isValidPalindrome(self,s):
    l,r = 0, len(s) - 1

    while l < r:
        while l < r  and not self.isAlphaNum(s[l]):
            l += 1

        while r > l and not self.isAlphaNum(s[r]):
            r -= 1

        if s[l].lower() != s[r].lower():
            return False

        l += 1
        r -= 1

    return True

def isAlphaNum(self,c):
    return (ord("A") <= ord(c) <= ord("Z") and ord("a") <= ord(c) <= ord("z") or ord("0") <= ord(c) <= ord("9"))


# Number 8: Invert Tree
# Given the root of a binary tree, invert the tree, and return its root.

class TreeNode:
    def __init__(self,right,left,val):
        self.right = right
        self.left = left
        self.val = val

    def invert(self,root):
        if not root:
            return None

        left,right = root.left, root.right

        left,right = right,left

        self.invert(root.left)
        self.invert(root.right)

        return root

#  Number 9: Add 2 Numbers
# You are given two **non-empty** linked lists representing two non-negative integers. 
# The digits are stored in **reverse order**, and each of their nodes contains a single digit. 
# Add the two numbers and return the sum as a linked list.
# You may assume the two numbers do not contain any leading zero, except the number 0 itself.

class Node:
    def __init__(self,val,next):
        self.val = val
        self.next = next


    def add2Numbers(self,list1,list2):
        carry = 0
        dummy = Node(0)
        current = dummy

        while list1 or list2 or carry:
            
            value1 = list1.val if list1 else 0
            value2 = list2.val if list2 else 0

            value = value1 + value2 + carry

            value = value % 10
            carry = value // 10

            current.next = Node(value)

            list1 = list1.next if list1 else None
            list2 = list2.next if list2 else None
            current = current.next


        return dummy.next

# Number 10: Copy List with Random Pointer
# A linked list of length `n` is given such that each node contains an additional random pointer, which could point to any node in the list, or `null`.
# Construct a **deep copy** of the list. The deep copy should consist of exactly `n` **brand new** nodes, where each new node has its value set to the value of its corresponding original node. Both the `next` and `random` pointer of the new nodes should point to new nodes in the copied list such that the pointers in the original list and copied list represent the same list state. **None of the pointers in the new list should point to nodes in the original list**.
# For example, if there are two nodes `X` and `Y` in the original list, where `X.random --> Y`, then for the corresponding two nodes `x` and `y` in the copied list, `x.random --> y`.
# Return *the head of the copied linked list*.
# The linked list is represented in the input/output as a list of `n` nodes. Each node is represented as a pair of `[val, random_index]` where:
# - `val`: an integer representing `Node.val`
# - `random_index`: the index of the node (range from `0` to `n-1`) that the `random` pointer points to, or `null` if it does not point to any node.
# Your code will **only** be given the `head` of the original linked list.

class Node:
    def init(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random

    def copy(head):
        oldToCopy = {None: None}
        current = head

        while current:
            copy = Node(current.val)
            oldToCopy[current] = copy
            current = current.next

        current = head

        while current:
            copy = oldToCopy[current]
            copy.random = oldToCopy[current.random]
            copy.next = oldToCopy[current.next]
            current = current.next


        return oldToCopy[head]