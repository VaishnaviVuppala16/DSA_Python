class Rearrange:
    def rearrange(self, arr):
        n = len(arr)

        # Store positive and negative elements separately
        pos = []
        neg = []

        # Separate positive and negative elements
        for num in arr:
            if num >= 0:
                pos.append(num)  # Store positive elements
            else:
                neg.append(num)  # Store negative elements

        # Initialize pointers
        i = 0
        p = 0
        q = 0

        # Place positive and negative elements alternately
        while p < len(pos) and q < len(neg):
            arr[i] = pos[p]  # Place positive element
            i += 1
            p += 1

            arr[i] = neg[q]  # Place negative element
            i += 1
            q += 1

        # Copy remaining positive elements
        while p < len(pos):
            arr[i] = pos[p]
            i += 1
            p += 1

        # Copy remaining negative elements
        while q < len(neg):
            arr[i] = neg[q]
            i += 1
            q += 1
