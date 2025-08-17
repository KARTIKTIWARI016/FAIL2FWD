def group_anagrams(words):
    groups = []
    while words:
        word = words.pop()
        group = [word]
        for other in words[:]:
            if sorted(word) == sorted(other):
                group.append(other)
                words.remove(other)
        groups.append(group)
    return groups

words = input("Enter words separated by space:\n").split()
print("Anagram Groups:", group_anagrams(words))
