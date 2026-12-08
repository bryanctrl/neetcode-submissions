class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        keys = defaultdict(list)
        for i in strs:
            check = [0] * 26
            for char in i:
                check[ord(char) - ord('a')] += 1 
            
            keys[tuple(check)].append(i)

        return list(keys.values())
