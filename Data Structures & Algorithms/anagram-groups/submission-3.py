class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        check = defaultdict(list)
        for word in strs:
            wordCount = ''.join(sorted(word))
            check[wordCount].append(word)

        return list(check.values())
