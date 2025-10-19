def remove_consecutive_duplicates(s: str) -> str:
    if not s:
        return ""
    
    result = [s[0]]
    
    for char in s[1:]:
        if char != result[-1]:
            result.append(char)
    
    return "".join(result)
print(remove_consecutive_duplicates("aabbccddeee"))
