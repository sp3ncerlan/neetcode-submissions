class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        minimum_length = min(len(w) for w in strs)

        for i in range(minimum_length):
            curr_letter = strs[0][i]

            for word in strs[1:]:
                if curr_letter != word[i]:
                    return strs[0][:i]

        return strs[0][:minimum_length]