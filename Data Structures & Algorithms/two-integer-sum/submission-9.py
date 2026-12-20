class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_n_id = [(num, idx) for idx, num in enumerate(nums)]
        num_n_id.sort()
        for idx, info1 in enumerate(num_n_id):
            for info2 in num_n_id[idx + 1:]:
                if info1[0] + info2[0] == target:
                    res = [info1[1], info2[1]]
                    res.sort()
                    return res
        return [0, 0]