
n = int(input("Enter array size: "))

arr = list(map(int, input("Enter array elements: ").split()))

ms = float('-inf')  # Maximum subarray sum
cs = 0              # Current subarray sum

for i in range(len(arr)):
    cs = cs + arr[i]       # Add current element

    ms = max(ms, cs)       # Update maximum sum

    if cs < 0:
        cs = 0             # Reset current sum

print("Maximum Subarray Sum:", ms)
