# 1. Calculate the length of a string without using len()
def string_length(s):
    count = 0
    for _ in s:
        count += 1
    return count

# 2. Count occurrences of a substring
def count_substring(s, sub):
         return s.count(sub)

# 3. Create a string made of first, middle and last character
def first_middle_last(s):
         mid = len(s) // 2
         return s[0] + s[mid] + s[-1]

# 4. Create a string made of middle three characters
def middle_three(s):
         mid = len(s) // 2
         return s[mid-1:mid+2]

# 5. Insert one string into the middle of another string
def insert_middle(s1, s2):
         mid = len(s1) // 2
         return s1[:mid] + s2 + s1[mid:]

# 6. Create a string made of first, last and middle characters of two   strings
def mix_strings(s1, s2):
         return s1[0] + s2[0] + s1[len(s1)//2] + s2[len(s2)//2] +s1[-1] +s2[1]

# 7. Arrange string characters such that lowercase letters should come first
def arrange_lowercase_first(s):
         lower = "".join([c for c in s if c.islower()])
         upper = "".join([c for c in s if c.isupper()])
         return lower + upper

# 8. Count all letters, digits, and special symbols
def count_types(s):
         letters = sum(c.isalpha() for c in s)
         digits = sum(c.isdigit() for c in s)
         symbols = len(s) - letters - digits
         return letters, digits, symbols

# 9. Find all occurrences of “USA” in a given string ignoring case
def find_usa(s):
         return s.lower().count("usa")

# 10. Given a string, return the sum and average of the digits that appear in it
def sum_and_average(s):
        digits = [int(c) for c in s if c.isdigit()]
        total = sum(digits)
        avg = total / len(digits) if digits else 0
        return total, avg

# 11. Reverse a given string
def reverse_string(s):
        return s[::-1]

# ---------------- TESTING ----------------
sample = "Hello$World123USAusa"

print("1. Length:", string_length(sample))
print("2. Count of 'l':", count_substring(sample, "l"))
print("3. First-Middle-Last:", first_middle_last("James"))
print("4. Middle Three:", middle_three("JhonDipPeta"))
print("5. Insert Middle:", insert_middle("Ault", "Kelly"))
print("6. Mix Strings:", mix_strings("America", "Japan"))
print("7. Lowercase First:", arrange_lowercase_first("PyNaTive"))
print("8. Count Types (letters, digits, symbols):", count_types(sample))
print("9. Occurrences of 'USA':", find_usa(sample))
print("10. Sum & Average of digits:", sum_and_average(sample))
print("11. Reverse:", reverse_string(sample))

