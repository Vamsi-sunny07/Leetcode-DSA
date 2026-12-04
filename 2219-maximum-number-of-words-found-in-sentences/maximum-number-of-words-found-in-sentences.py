class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        max_words = 0
        for sentence in sentences:
            words = sentence.count(" ") + 1
            if words > max_words:
                max_words = words
        return max_words