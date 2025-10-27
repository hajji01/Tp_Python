def score_of_string(s: str) -> int:
    return sum(abs(ord(s[i]) - ord(s[i - 1])) for i in range(1, len(s)))

print(score_of_string("hello"))  
print(score_of_string("zaz"))    
