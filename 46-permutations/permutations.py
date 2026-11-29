class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if len(nums)==1:
            return [nums]
        else:
            out = []
            for index in range(len(nums)):
                remaining = nums[:index]+ nums[index+1:]
                current_index =  [nums[index]]

                for permutation in self.permute(remaining):
                    out.append(current_index + permutation)

            return out
        