def find_celebrity(n, matrix):
    # add all people to a list as candidates
    candidates = list(range(n))
    
    # eliminate until 1 candidate is left (Decrease and Conquer)
    while len(candidates) > 1:
        # pick any two candidates
        A = candidates.pop(0)
        B = candidates.pop(0)
        
        # if A knows B, A cannot be the celebrity
        if matrix[A][B] == 1:
            candidates.append(B) # put B back into the list
        else:
            # if A doesn't know B, B cannot be the celebrity
            candidates.append(A) # put A back into the list
            
    # only 1 person left
    potential_celeb = candidates[0]
    
    # test if this remaining person is actually a celebrity
    for i in range(n):
        if i != potential_celeb:
            # 1. if the potential celeb knows someone (matrix value 1), they are not a celeb
            # 2. if someone doesn't know the potential celeb (matrix value 0), they are not a celeb
            if matrix[potential_celeb][i] == 1 or matrix[i][potential_celeb] == 0:
                return -1 # no celebrity
                
    # if it passes all checks, the person we found is definitely the celebrity
    return potential_celeb
