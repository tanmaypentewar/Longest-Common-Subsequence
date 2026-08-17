# Longest Common Subsequence (LCS)

def build_lcs_table(seq1, seq2):
    m = len(seq1)
    n = len(seq2)

    
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Fill the table
    for i in range(1, m + 1):
        for j in range(1, n + 1):

            if seq1[i - 1] == seq2[j - 1]:
                # Characters match
                dp[i][j] = dp[i - 1][j - 1] + 1

            else:
                # Characters don't match
                dp[i][j] = max(dp[i - 1][j],
                               dp[i][j - 1])

    return dp


def reconstruct_lcs(seq1, seq2, dp):
    i = len(seq1)
    j = len(seq2)

    lcs = []

    
    while i > 0 and j > 0:

        if seq1[i - 1] == seq2[j - 1]:
            lcs.append(seq1[i - 1])
            i -= 1
            j -= 1

        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1

        else:
            j -= 1

    
    lcs.reverse()

    return lcs


def print_dp_table(seq1, seq2, dp):
    print("\nDP TABLE:")
    print("      ", end="")

    for ch in seq2:
        print(f"{ch:4}", end="")
    print()

    for i in range(len(dp)):
        if i == 0:
            print("  ", end="")
        else:
            print(f"{seq1[i - 1]} ", end="")

        for value in dp[i]:
            print(f"{value:4}", end="")

        print()


def lcs(seq1, seq2):
    # Build DP table
    dp = build_lcs_table(seq1, seq2)

    # Reconstruct LCS
    result = reconstruct_lcs(seq1, seq2, dp)

    return dp, result



seq1 = "ABCBDAB"
seq2 = "BDCABA"

dp, result = lcs(seq1, seq2)

print("Sequence 1:", seq1)
print("Sequence 2:", seq2)

print_dp_table(seq1, seq2, dp)

print("\nLongest Common Subsequence:", "".join(result))
print("Length of LCS:", len(result))