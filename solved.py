def is_anagram(s1, s2):
 return sorted(s1) == sorted(s2)


if __name__ == "__main__":
    print(is_anagram("listen", "silent"))   # expected True
    print(is_anagram("triangle", "integral")) # expected True
    print(is_anagram("apple", "papel"))     # expected True
    print(is_anagram("rat", "car"))         # expected False
    print(is_anagram("aabb", "ab"))          # expected False