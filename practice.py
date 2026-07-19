def isPalindrome(s):
    ''' Check if string is palindrome or not 
    Returns true or false 
    argument: string
    '''
    s_lower=s.lower()
    ans_str=''
    for i in s_lower:
        if i.isalpha():
            ans_str.join(i)

    print(ans_str==ans_str[::-1])
    
isPalindrome('radar, radar')


def last_string(s):
    ''' Return the length of last string '''
    split_list=s.split(' ')
    size=len(split_list)
    ans=len(split_list[size-1])
    return ans

ans=last_string('Hello World')
print(ans)