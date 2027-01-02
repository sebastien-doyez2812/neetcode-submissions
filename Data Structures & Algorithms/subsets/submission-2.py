class Solution:
    def subsets(self, nums):
        result = []
        path = []

        def backtrack(start):
            result.append(path[:])  # copie, sinon tout devient [] à la fin

            for i in range(start, len(nums)):
                # 1. Choisir
                path.append(nums[i])
                # 2. Explorer uniquement les éléments suivants (évite les doublons d'ordre)
                backtrack(i + 1)
                # 3. Annuler le choix
                path.pop()

        backtrack(0)
        return result
