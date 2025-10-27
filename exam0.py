def length_of_last_word(s: str) -> int:
    s = s.rstrip()               
    if not s:
        return 0
    i = len(s) - 1
    length = 0
    while i >= 0 and s[i] != ' ':
        length += 1
        i -= 1
    return length

# Démo
tests = ["Hello World", " Envole-moi vers la lune ", "Luffy est toujours Joyboy", "   "]
for t in tests:
    print(repr(t), "->", length_of_last_word(t))