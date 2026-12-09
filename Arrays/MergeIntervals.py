
def merge(intervals):

    # Step 1: Sort intervals based on starting value
    intervals.sort(key=lambda x: x[0])

    # Step 2: Create a list to store merged intervals
    result = []

    # Step 3: Iterate through all intervals
    for i in range(len(intervals)):

        # Step 4: Check whether the list is empty
        # OR current interval does not overlap with previous interval
        if not result or result[-1][1] < intervals[i][0]:

            # Add current interval
            result.append(intervals[i])

        else:

            # Step 5: Merge overlapping intervals
            result[-1][1] = max(result[-1][1], intervals[i][1])

    # Step 6: Return merged intervals
    return result


# Main function
def main():

    # Take number of intervals
    n = int(input("Enter number of intervals: "))

    intervals = []

    # Take interval values at runtime
    print("Enter starting and ending values:")

    for i in range(n):
        start, end = map(int, input().split())
        intervals.append([start, end])

    # Call merge function
    result = merge(intervals)

    # Print merged intervals
    print("Merged intervals:")

    for interval in result:
        print(interval)


# Program execution starts here
if __name__ == "__main__":
    main()
