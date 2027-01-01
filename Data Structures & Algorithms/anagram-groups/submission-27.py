class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        maps = {}

        for i, n in enumerate(strs):
            counts = [0] * 26
            for char in n:
                counts[ord(char) - ord('a')] += 1
            
            if tuple(counts) not in maps:
                maps[tuple(counts)] = ([n])
                continue
            
            maps[tuple(counts)].append(n)

        return list(maps.values())            