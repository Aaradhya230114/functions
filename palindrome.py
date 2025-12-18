def palindrome(word):
    left=0
    right=len(word)-1
    while right>=left:
        if not word[left]==word[right]:
            return False
        left+=1
        right-=1
    return True
print(palindrome("level"))
print(palindrome("school"))



