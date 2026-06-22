def analyze_segments(segments, start, end):
    # base case: if only one segment is left
    if start == end:
        segment = segments[start]
        segment_id = segment['id']
        records = segment['records']
        
        # count the corrupted records
        corrupted_count = 0
        for record in records:
            if record is None or record < 0:
                corrupted_count += 1
                
        total_records = len(records)
        
        # calculate the error density
        density = 0
        if total_records > 0:
            density = corrupted_count / total_records
        
        return (corrupted_count, segment_id, density)

    # divide the array in half
    mid = (start + end) // 2
    
    # calculate left and right parts separately
    left_corrupted, left_max_id, left_max_density = analyze_segments(segments, start, mid)
    right_corrupted, right_max_id, right_max_density = analyze_segments(segments, mid + 1, end)
    
    # total corrupted records
    total_corrupted = left_corrupted + right_corrupted
    
    # keep the info of the side with higher density
    if left_max_density >= right_max_density:
        overall_max_id = left_max_id
        overall_max_density = left_max_density
    else:
        overall_max_id = right_max_id
        overall_max_density = right_max_density
        
    return (total_corrupted, overall_max_id, overall_max_density)
