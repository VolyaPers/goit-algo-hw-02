from collections import deque

def is_palindrome(string: str) -> bool:
  
    normalized = string.lower().replace(" ", "")
    
    char_deque = deque(normalized)
    
    while len(char_deque) > 1:
        left = char_deque.popleft()
        right = char_deque.pop()
        
        if left != right:
            return False
    
    return True


if __name__ == "__main__":
    test_cases = [
        "hello",           
        "racecar",         
        "A man a plan a canal Panama",  
        "Was it a car or a cat I saw",  
        "Madam",           
        "python",          
        "noon",            
        "level",        
    ]
    
    print("Перевірка паліндромів:")
    print("-" * 50)
    for test in test_cases:
        result = is_palindrome(test)
        print(f"'{test}' -> {result}")