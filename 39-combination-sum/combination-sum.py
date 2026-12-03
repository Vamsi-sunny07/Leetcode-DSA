class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result = []
        candidates.sort()

        def backtrack(start: int, path: list[int], remaining: int) -> None:
            if remaining == 0:
                result.append(path.copy())
                return

            for i in range(start, len(candidates)):
                # Pruning: since candidates is sorted, no subsequent number can fit
                if candidates[i] > remaining:
                    break

                path.append(candidates[i])
                # Pass `i` instead of `i + 1` because we can reuse the same element
                backtrack(i, path, remaining - candidates[i])
                path.pop()

        backtrack(0, [], target)
        return result
        