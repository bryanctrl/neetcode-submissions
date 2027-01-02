class Solution:
    def isPalindrome(self, s: str) -> bool:        
        clean_text = "".join(char for char in s if char.isalnum())
        clean_text = clean_text.lower()
        end = len(clean_text) - 1
        
        for i in range(len(clean_text) // 2):
            if clean_text[i] == clean_text[end]:
                end -= 1
                continue
            return False
        
        return True
