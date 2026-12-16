
class NextPermutation:

    def nextPermutation(self, nums):

        n = len(nums)
        pivot = -1

        # Step 1: Find pivot from right to left
        for i in range(n - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                pivot = i
                break

        # Step 2: Find next greater element and swap
        if pivot != -1:
            for j in range(n - 1, -1, -1):
                if nums[j] > nums[pivot]:

                    nums[j], nums[pivot] = nums[pivot], nums[j]

                    break

        # Step 3: Reverse the suffix
        l = pivot + 1
        h = n - 1

        while l <= h:

            nums[l], nums[h] = nums[h], nums[l]

            l += 1
            h -= 1


# Driver Code
if __name__ == "__main__":

    # Read array size
    n = int(input("Enter array size: "))

    # Read array elements
    nums = list(map(int, input("Enter array elements: ").split()))

    # Create object
    obj = NextPermutation()

    # Call nextPermutation method
    obj.nextPermutation(nums)

    # Print next permutation
    print("Next Permutation:")

    print(*nums)
