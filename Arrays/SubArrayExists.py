class SubArrayExists:

    # Function to check whether a zero-sum subarray exists
    def subArrayExists(self, arr):

        cs = 0

        # Store previously calculated prefix sums
        seen = set()

        for i in range(len(arr)):

            # Calculate current prefix sum
            cs += arr[i]

            # If sum becomes zero, subarray exists
            if cs == 0:
                return True

            # Check whether the same prefix sum appeared before
            if cs in seen:
                return True

            # Store the current prefix sum
            seen.add(cs)

        return False


# Driver code
if __name__ == "__main__":

    # Read array size
    n = int(input())

    # Read array elements
    arr = list(map(int, input().split()))

    # Create object
    obj = SubArrayExists()

    # Call function and print result
    print(obj.subArrayExists(arr))
