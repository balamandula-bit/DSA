class Solution:
    def recoverOrder(self, order: List[int], friends: List[int]) -> List[int]:
        comp = set(friends)
        ans = []

        for pos in order:
            if pos in comp:
                ans.append(pos)

        
        return ans 
        