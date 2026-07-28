from typing import List


class Solution:
    @staticmethod
    def twosum(nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            hashmap[nums[i]] = i
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in hashmap and hashmap[complement] != i:
                return [i, hashmap[complement]]
        # If no valid pair is found, return an empty list
        return []

if __name__ == "__main__":
        # 1. Create an instance of your class
        sol = Solution()

        # 2. Define your test data
        test_nums = [6,2,7,11,15,4,5]
        test_target = 9

        # 3. Call the method and store the result
        output = sol.twosum(test_nums, test_target)

        # 4. Print the output to the terminal
        print("The indices are:", output)
