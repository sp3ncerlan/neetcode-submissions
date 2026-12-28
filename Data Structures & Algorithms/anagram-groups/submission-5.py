class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        key_to_word = {} # 26 letter key : word list

        for word in strs:
            key = [0] * 26
            for char in word:
                key[ord(char) - ord('a')] += 1

            if tuple(key) not in key_to_word:
                key_to_word[tuple(key)] = []
                
            key_to_word[tuple(key)].append(word)
        
        return list(key_to_word.values())
