def cezar(txt, shift):
    result = []

    for char in txt:
        if char >= 'a' and char <= 'z':
            offset = ord('a')
            novi_znak = (ord(char) - offset + shift) % 26 + offset
            result.append(chr(novi_znak))
        elif char >= 'A' and char <= 'Z':
            offset = ord('A')
            novi_znak = (ord(char) - offset + shift) % 26 + offset
            result.append(chr(novi_znak))
        else:
            result.append(char)

    return ''.join(result)

## Promjer korištenja funkcije cezar:
# cezar("abc", 3)