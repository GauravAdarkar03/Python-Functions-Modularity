def count_vowels(text, case_sensitive=False):
    count = 0
    if case_sensitive:
        vowels="aeiou"
    else:
        vowels="aeiouAEIOU"

    for char in text:
        if char in vowels:
            count +=1

    return count

text1 = "Hello World"
text2 = "Education is Important"
text3 = "PYTHON Programming"

texts = [text1, text2, text3]

for text in texts:
    
    # default parameter (case_sensitive=False)
    count_default = count_vowels(text)
    print(f"Text: '{text}' - Vowels (case_sensitive=False): {count_default}")
    
    # case_sensitive=True
    count_case = count_vowels(text, case_sensitive=True)
    print(f"Text: '{text}' - Vowels (case_sensitive=True): {count_case}")