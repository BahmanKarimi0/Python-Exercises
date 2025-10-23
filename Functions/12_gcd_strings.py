def gcd_strings(s1: str, s2: str) -> str:
    if s1 + s2 != s2 + s1:
        return ""
    # Euclidean algorithm on lengths to find the greatest common divisor length
    len_s1, len_s2 = len(s1), len(s2)
    while len_s2:
        len_s1, len_s2 = len_s2, len_s1 % len_s2
    return s1[:len_s1]


print(gcd_strings("ABCABC", "ABC"))       # "ABC"
print(gcd_strings("ABABAB", "ABAB"))      # "AB"
print(gcd_strings("AB", "ABABABABAB"))    # "AB"
print(gcd_strings("LEET", "CODE"))        # ""




