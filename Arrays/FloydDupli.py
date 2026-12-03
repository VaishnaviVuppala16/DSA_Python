def findDuplicate(nums):
    slow=0                      # Initialize slow pointer
    fast=0                      # Initialize fast pointer
    while True:                 # First loop: Find meeting point
        slow=nums[slow]         # Move slow by one step
        fast=nums[nums[fast]]   # Move fast by two steps
        if slow==fast:     # Check if both pointers meet
            break           # Exit the loop
    slow=0                 # Reset slow to starting index
    while slow!=fast:      # Second loop: Find cycle entrance
        slow=nums[slow]    # Move slow by one step
        fast=nums[fast]    # Move fast by one step
    return slow            # Return duplicate number

nums=list(map(int,input("Enter array elements: ").split())) # Read array elements
print("Duplicate number:",findDuplicate(nums)) # Print duplicate number
