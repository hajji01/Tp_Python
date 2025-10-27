def longest_palindrome(s: str) -> str:
    if len(s) < 2:
        return s

    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:
            l -= 1
            r += 1
        return l + 1, r  

    best = (0, 1)
    for i in range(len(s)):
        l1, r1 = expand(i, i)
        if r1 - l1 > best[1] - best[0]:
            best = (l1, r1)
        l2, r2 = expand(i, i + 1)
        if r2 - l2 > best[1] - best[0]:
            best = (l2, r2)

    return s[best[0]:best[1]]

# Démo
print(longest_palindrome("babad"))  
print(longest_palindrome("cbbd")) 
print(longest_palindrome("tretrejkz"))   
