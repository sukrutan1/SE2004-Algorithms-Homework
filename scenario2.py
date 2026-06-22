def find_first_failure(stations):
    # using binary search logic
    low = 0
    high = len(stations) - 1
    
    first_fault_index = -1  # returns -1 if no fault is found
    
    while low <= high:
        mid = (low + high) // 2
        
        if stations[mid] == "FAIL":
            # we found a failed station, but not sure if it's the "first" one
            # so we continue searching on the left side
            first_fault_index = mid
            high = mid - 1
        else:
            # if it's an OK station, the fault must be on the right side
            low = mid + 1
            
    return first_fault_index
