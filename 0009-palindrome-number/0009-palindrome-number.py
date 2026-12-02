class Solution:
    def isPalindrome(self, x: int) -> bool:
        ans=0
        n=x
        while x>0:
            last=x%10
            ans=ans*10+last
            x//=10
        return ans==n