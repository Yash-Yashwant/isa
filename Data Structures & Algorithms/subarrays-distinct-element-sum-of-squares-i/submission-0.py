class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        total=0
        for i in range(len(nums)):
            seen=set()
            for j in range(i, len(nums)):
                seen.add(nums[j])
                total+=len(seen)**2
        return total

                






# //
# i=0
# j=0

# 1
# append(1)
# total

# j=1
# append(2)
# 1, 2

# total

# j=2

# 1, 2, 1

# i=1
# j=1

# 2


# //
        

        


