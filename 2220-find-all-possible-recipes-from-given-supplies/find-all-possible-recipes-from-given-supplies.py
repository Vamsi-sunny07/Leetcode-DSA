from collections import defaultdict, deque
from typing import List


class Solution:
    def findAllRecipes(
        self, recipes: List[str], ingredients: List[List[str]], supplies: List[str]
    ) -> List[str]:
        available = set(supplies)
        indegree: dict[str, int] = {}
        dependents: dict[str, List[str]] = defaultdict(list)

        for recipe, ing_list in zip(recipes, ingredients):
            missing = 0
            for ing in ing_list:
                if ing not in available:
                    missing += 1
                    dependents[ing].append(recipe)
            indegree[recipe] = missing

        queue = deque([r for r, deg in indegree.items() if deg == 0])
        result: List[str] = []

        while queue:
            curr = queue.popleft()
            result.append(curr)

            for nxt in dependents[curr]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)

        return result