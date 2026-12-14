class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        # Time Complexity: O(m*n log n)
        # Space Complexity: O(m * n)
        # for word in strs:
        #     wordCount = ''.join(sorted(word))
        #     res[wordCount].append(word)

        for word in strs:
            charFreq = [0] * 26
            for c in word:
                charFreq[ord(c) - ord('a')] += 1
            res[tuple(charFreq)].append(word)

        return list(res.values())
