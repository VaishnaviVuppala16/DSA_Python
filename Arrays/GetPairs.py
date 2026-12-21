class GetPairs:

    def getPairs(self, arr):

        l = 0  # Left pointer
        r = len(arr) - 1  # Right pointer

        arr.sort()  # Sort the array in ascending order

        ans = []  # Stores unique pairs

        # Continue until both pointers meet
        while l < r:

            sum_val = arr[l] + arr[r]  # Calculate sum

            # If sum is zero, we found a pair
            if sum_val == 0:

                pair = []  # Create a new pair

                pair.append(arr[l])  # Add left element
                pair.append(arr[r])  # Add right element

                ans.append(pair)  # Add pair to the answer

                lv = arr[l]  # Store current left value

                # Skip duplicate left elements
                while l < r and arr[l] == lv:
                    l += 1

                rv = arr[r]  # Store current right value

                # Skip duplicate right elements
                while l < r and arr[r] == rv:
                    r -= 1

            # If sum is negative, increase left pointer
            elif sum_val < 0:
                l += 1

            # If sum is positive, decrease right pointer
            else:
                r -= 1

        return ans  # Return all unique pairs
