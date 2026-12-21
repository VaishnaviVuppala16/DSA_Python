class CommonElements:
    def commonElements(self, a, b, c):

        ans = []  # Stores common elements

        i = 0
        j = 0
        k = 0  # Three pointers for three arrays

        # Continue until any one array reaches its end
        while i < len(a) and j < len(b) and k < len(c):

            # Check whether all three elements are equal
            if a[i] == b[j] == c[k]:

                # Check whether the element is not already added
                if not ans or ans[-1] != a[i]:
                    ans.append(a[i])  # Add common element

                i += 1  # Move pointer of array a
                j += 1  # Move pointer of array b
                k += 1  # Move pointer of array c

            # If a[i] is smallest, move pointer i
            elif a[i] < b[j]:
                i += 1

            # If b[j] is smallest, move pointer j
            elif b[j] < c[k]:
                j += 1

            # Otherwise, move pointer k
            else:
                k += 1

        return ans  # Return common elements
