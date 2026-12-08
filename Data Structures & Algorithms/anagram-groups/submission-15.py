class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        keys = {}
        for i in strs:
            check = [0] * 26
            for char in i:
                check[ord(char) - ord('a')] += 1 

            if tuple(check) not in keys:
                keys[tuple(check)] = []
            
            keys[tuple(check)].append(i)

        return list(keys.values())
