def find_lcs(dna1, dna2):
    m = len(dna1)
    n = len(dna2)
    
    # create an (m+1) x (n+1) matrix filled with zeros to compare the letters of the two words
    dp_table = [[0] * (n + 1) for _ in range(m + 1)]
    
    # fill the table (finding the length of the common subsequence)
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if dna1[i - 1] == dna2[j - 1]:
                # if letters match, add 1 to the diagonal (top-left) value
                dp_table[i][j] = dp_table[i - 1][j - 1] + 1
            else:
                # if they don't match, take the maximum value from the top or left and carry it down
                dp_table[i][j] = max(dp_table[i - 1][j], dp_table[i][j - 1])
                
    # the number at the bottom-right corner of the table gives us the length of the LCS
    lcs_length = dp_table[m][n]
    
    # extract the sequence using Backtracking
    lcs_sequence = ""
    i = m
    j = n
    
    # start from the bottom-right corner of the table and go backwards (up and left)
    while i > 0 and j > 0:
        if dna1[i - 1] == dna2[j - 1]:
            # if the letters are the same, this letter is part of our common sequence!
            lcs_sequence = dna1[i - 1] + lcs_sequence # build the sequence by prepending
            i -= 1
            j -= 1
        elif dp_table[i - 1][j] > dp_table[i][j - 1]:
            # if the value above is greater, move up
            i -= 1
        else:
            # if the value on the left is greater, move left
            j -= 1
            
    return lcs_length, lcs_sequence
