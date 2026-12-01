def minJumps(arr):
    fe, ce, j = 0, 0, 0  # Farthest reach, current boundary, jump count

    for i in range(len(arr) - 1):  # Traverse until the second-last index

        fe = max(fe, i + arr[i])  # Update the farthest reachable index

        if fe <= i:  # Check whether we are stuck at the current index
            return -1

        if i == ce:  # Check whether we reached the current jump boundary
            ce = fe  # Update boundary for the next jump
            j += 1   # Increment the jump count

    return j  # Return minimum jumps


# Take array size from the user
n = int(input("Enter array size: "))

# Take array elements at runtime
arr = list(map(int, input("Enter array elements: ").split()))

# Check whether the entered size matches the array length
if len(arr) != n:
    print("Please enter exactly", n, "elements")
else:
    # Call the function and display the result
    print("Minimum jumps:", minJumps(arr))
