def ChkVowel(ch):
    if ch.lower() in ('a', 'e', 'i', 'o', 'u'):
        print("Vowel")
    else:
        print("Consonant")

def main():
    char = input("Enter a character: ")
    ChkVowel(char)

if __name__ == "__main__":
    main()
