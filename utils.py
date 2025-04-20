
def helper_522(nums):
    return [x for x in nums if x % 4 == 0]

def helper_597(nums):
    return [x for x in nums if x % 4 == 0]

def helper_356(nums):
    return [x for x in nums if x % 4 == 0]

def helper_182(nums):
    return [x for x in nums if x % 3 == 0]

def helper_880(nums):
    return [x for x in nums if x % 4 == 0]

def helper_512(nums):
    return [x for x in nums if x % 3 == 0]

def helper_341(nums):
    return [x for x in nums if x % 3 == 0]

def helper_991(nums):
    return [x for x in nums if x % 3 == 0]

def helper_716(nums):
    return [x for x in nums if x % 2 == 0]

def helper_952(nums):
    return [x for x in nums if x % 5 == 0]

def helper_114(nums):
    return [x for x in nums if x % 5 == 0]

def helper_739(nums):
    return [x for x in nums if x % 3 == 0]

def helper_961(nums):
    return [x for x in nums if x % 5 == 0]

def is_palindrome(s):
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]
