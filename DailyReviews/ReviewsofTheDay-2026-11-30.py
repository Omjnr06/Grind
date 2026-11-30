# Number 1: Max Depth of Tree
# Given the `root` of a binary tree, return *its maximum depth*.
# A binary tree's **maximum depth** is the number of nodes along the longest path 
# from the root node down to the farthest leaf node.

class TreeNode:
    def __init__(self,left,right,val):
        self.val = val
        self.left = left
        self.right = right

    def maxDepth(self,root):
        if not root:
            return 0

        return 1 + max(self.maxDepth(root.right),self.maxDepth(root.left))

# Number 2: Copy List with Random Pointer
# A linked list of length n is given such that each node contains an additional 
# random pointer, which could point to any node in the list, or null.
# Construct a **deep copy** of the list. The deep copy should consist of exactly `n` **brand new** nodes, where each new node has its value set to the value of its corresponding original node. Both the `next` and `random` pointer of the new nodes should point to new nodes in the copied list such that the pointers in the original list and copied list represent the same list state. **None of the pointers in the new list should point to nodes in the original list**.
# For example, if there are two nodes `X` and `Y` in the original list, where `X.random --> Y`, then for the corresponding two nodes `x` and `y` in the copied list, `x.random --> y`.
# Return *the head of the copied linked list*.
# The linked list is represented in the input/output as a list of `n` nodes. Each node is represented as a pair of `[val, random_index]` where:
# - `val`: an integer representing `Node.val`
# - `random_index`: the index of the node (range from `0` to `n-1`) that the `random` pointer points to, or `null` if it does not point to any node.
# Your code will **only** be given the `head` of the original linked list.

class Node:
    def __init__(self,next,val):
        self.val = val
        self.next = next


    def copyList(head):
        oldToCopy = {None: None}
        current = head

        while current:
            copy = Node(current.val)
            oldToCopy[current] = copy
            current = current.next

        current = head

        while current:
            copy = oldToCopy[current]
            copy.next = oldToCopy[current.next]
            copy.random = oldToCopy[current.random]
            current = current.next

        return oldToCopy[head]

# Number 3: Lowest Common Ancestor of a BST
# Given a binary search tree (BST), find the lowest common ancestor (LCA) node of two given nodes in the BST.
# According to the definition of LCA on Wikipedia: 
# “The lowest common ancestor is defined between two nodes 
# `p` and `q` as the lowest node in `T` that has both `p` and `q` as descendants 
# (where we allow **a node to be a descendant of itself**).”

class TreeNode:
    def __init__(self,val,left,right):
        self.val = val
        self.right = right
        self.left = left

    def isLowestCommonAncestor(self,root,p,q):
        current = root

        if current.val > p.val and current.val > q.val:
            current = current.left
        elif current.val < p.val and current.val < q.val:
            current = current.right
        else:
            return current


# Number 4: Invert Tree
# Given the root of a binary tree, invert the tree, and return its root.

class TreeNode:
    def __init__(self,right,left,val):
        self.left = left
        self.right = right
        self.val = val

    def invert(self,root):
        if not root:
            return

        p = root.left
        q = root.right
        p,q = q,p

        self.invert(root.left)
        self.invert(root.right)
        return root


# Number 5: Add 2 Numbers
# You are given two **non-empty** linked lists representing two non-negative integers. 
# The digits are stored in **reverse order**, and each of their nodes contains a single digit.
#  Add the two numbers and return the sum as a linked list.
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

# Number 6: 3Sum
# Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] 
# such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.
# Notice that the solution set must not contain duplicate triplets.

def threeSum(nums):
    
    nums.sort()
    result = []

    for x in range(len(nums)):
        
        if x > 0 and nums[x] == nums[x-1]:
            continue

        l,r = x + 1 , len(nums) -1

        value = nums[x] + nums[l] + nums[r]

        if value > 0:
            r -= 1

        if value < 0:
            l += 1

        else:
            result.append([nums[x],nums[l],nums[r]])
            l += 1

            while l < r and nums[l] == nums[l -1]:
                l += 1

    return result

# Number 7: Balanced Binary Search Tree
# Given a binary tree, determine if it is height-balanced.

class TreeNode:
    def __init__(self,left,right,val):
        self.val = val
        self.right = right
        self.left = left

    def balancedBST(self,root):
        def dfs(node):
            if not node:
                return [True,0]

            left,right = dfs(node.left),dfs(node.right)

            isBalanced = ((left[0] and right[0]) and  abs(left[1] - right[1]) <= 1)
            return [isBalanced, 1 + max(right[1],left[1])]
        return dfs(root)[0]


# Number 8: Diameter of Binary Search Tree
# Given the `root` of a binary tree, return *the length of the **diameter** of the tree*.
# The **diameter** of a binary tree is the **length** of the longest path between any two nodes in a tree. This path may or may not pass through the `root`.
# The **length** of a path between two nodes is represented by the number of edges between them.

class TreeNode:
    def __init__(self,left,right,val):
        self.left = left
        self.right = right
        self.val = val

    def diameter(self,root):
        self.result = 0

        def dfs(node):

            if not node:
                return 0

            left,right = dfs(node.left), dfs(node.right)

            self.result = max(self.result, left + right)

            return 1 + max(left,right)

        dfs(root)
        return self.result


# Number 9: Remove nth Node from End of the List
# Given the head of a linked list, 
# remove the nth node from the end of the list and return its head.

class Node:
    def __init__(self,val,next):
        self.val = val
        self.next = next

    def remove(head,n):
        dummy = Node(0,head)
        fast = head
        slow = dummy

        while fast and n > 0:
            fast = fast.next
            n -= 1

        while fast:
            fast = fast.next
            slow = slow.next

        slow.next = slow.next.next

        return dummy.next

# Number 10: Reorder List
# You are given the head of a singly linked-list. The list can be represented as:
# L0 → L1 → … → Ln - 1 → Ln
# Reorder the list to be on the following form:
# L0 → Ln → L1 → Ln - 1 → L2 → Ln - 2 → …
# You may not modify the values in the list's nodes. Only nodes themselves may be changed.

class Node:
    def __init__(self,val,next):
        self.val = val
        self.next = next

    def reorder(head):
        fast = head.next
        slow = head

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        secondHalf = slow.next
        prev = None

        while secondHalf:
            temp = secondHalf.next
            secondHalf.next = prev
            prev = secondHalf
            secondHalf = temp

        firstHalf,secondHalf = head,prev
        
        while secondHalf:
            temp1,temp2 = firstHalf.next,secondHalf.next
            firstHalf.next = secondHalf
            secondHalf.next = temp1
            firstHalf = temp1
            secondHalf = temp2

# Number 11: Search in Rotated Sorted Array
# There is an integer array nums sorted in ascending order (with distinct values).
# Prior to being passed to your function, nums is possibly left rotated at an unknown index k (1 <= k < nums.length) such that the resulting array is [nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]] (0-indexed). For example, [0,1,2,4,5,6,7] might be left rotated by 3 indices and become [4,5,6,7,0,1,2].
# Given the array nums after the possible rotation and an integer target, return the index of target if it is in nums, or -1 if it is not in nums.
# You must write an algorithm with O(log n) runtime complexity.

def search(nums,target):
    l,r = 0,len(nums) - 1

    while l <= r:
        
        mid = (l + r) // 2

        if nums[mid] == target:
            return mid

        if nums[mid] >= nums[l]:
            if target > nums[mid] or target < nums[l]:
                l = mid + 1
            else:
                r = mid -1
        else:
            if target < nums[mid] or target > nums[r]:
                r = mid -1
            else:
                l = mid + 1

    return -1

