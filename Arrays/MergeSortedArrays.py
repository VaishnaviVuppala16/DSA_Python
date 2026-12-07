
def merge(nums1, m, nums2, n):

    i = m - 1          # Last valid element in nums1
    j = n - 1          # Last element in nums2
    k = m + n - 1      # Last position in nums1

    while i >= 0 and j >= 0:

        if nums1[i] > nums2[j]:

            nums1[k] = nums1[i]  # Place larger element at the end
            i -= 1               # Move nums1 pointer backward
            k -= 1               # Move result pointer backward

        else:

            nums1[k] = nums2[j]  # Place larger element at the end
            j -= 1               # Move nums2 pointer backward
            k -= 1               # Move result pointer backward

    # Copy remaining elements from nums2, if any
    while j >= 0:

        nums1[k] = nums2[j]
        j -= 1
        k -= 1

    return nums1


# Take input at runtime
nums1 = list(map(int, input("Enter nums1 elements (including zeros): ").split()))
m = int(input("Enter number of valid elements in nums1: "))

nums2 = list(map(int, input("Enter nums2 elements: ").split()))
n = int(input("Enter number of elements in nums2: "))

# Call the function
result = merge(nums1, m, nums2, n)

print("Merged array:", result)
