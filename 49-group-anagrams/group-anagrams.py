from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups=defaultdict(list)

        for word in strs:
            group=tuple(sorted(word))
            groups[group].append(word)
        return list(groups.values())




        