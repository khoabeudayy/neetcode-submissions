# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        hashmap = {}
        for i in range(len(inorder)):
            hashmap[inorder[i]] = i

        pre_idx = 0

        def build(left, right):
            nonlocal pre_idx

            if left > right:
                return None

            root = TreeNode(preorder[pre_idx])
            pre_idx += 1

            mid = hashmap[root.val]

            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(inorder) - 1)
        