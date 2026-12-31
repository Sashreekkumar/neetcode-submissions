# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:    
        def dfs(node, result):
            if not node:
                result.append(None)
                return
            result.append(node.val)  
            dfs(node.left, result)           
            dfs(node.right, result)          

        res1 = []    
        res2 = []
        dfs(p, res1)
        dfs(q, res2)

        if res1 == res2:
            return True
        else:
            return False

    