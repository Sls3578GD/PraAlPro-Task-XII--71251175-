try:
    file1 = input("Input Name Of The First File : ")
    file2 = input("Input Name Of The Second File : ")

    with open(file1, "r") as f1:
        text1 = f1.read().lower()
    with open(file2, "r") as f2:
        text2 = f2.read().lower()

    word_file1 = set(text1.split())
    word_file2 = set(text2.split())
    same_word = word_file1.intersection(word_file2)

    print("\nWords That Shown On Both Files:")
    
    if len(same_word) > 0:
        for word in sorted(same_word):
            print("-", word)
    else:
        print("No Word Match On Both File.")

except FileNotFoundError:
    print("Error : File Not Found.")
    
except IOError:
    print("Error: File Cannot Be Read By System.")