class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        word_set = set(wordDict)
        memo = {}

        def dfs(start: int) -> list[str]:
            if start in memo:
                return memo[start]
            
            # Base case: reached the end of the string
            if start == len(s):
                return [""]
            
            sentences = []
            # Try every possible end index for the current prefix
            for end in range(start + 1, len(s) + 1):
                word = s[start:end]
                if word in word_set:
                    # Recursively solve for the remaining substring
                    sub_sentences = dfs(end)
                    for sub in sub_sentences:
                        if sub:
                            sentences.append(word + " " + sub)
                        else:
                            sentences.append(word)
                            
            memo[start] = sentences
            return sentences

        return dfs(0)