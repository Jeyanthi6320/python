def count_words(filename):
    totalcount = 0
    try:
        with open(filename, 'r') as file:
            for line in file:
                words = line.split()
                totalcount += len(words)
        return totalcount
    except FileNotFoundError:
        print("File not founs:")
        return 0

print("Word count:", count_words("modes.txt"))
