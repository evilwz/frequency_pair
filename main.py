ALPHABET = "йцукеёнгшщзхъфывапролджэячсмитьбю"

def difference(filename1, filename2):
    pairs = [c1+c2 for c1 in ALPHABET for c2 in ALPHABET]
    with open(filename1, "r", encoding="utf-8") as f1, open(filename2, "r", encoding="utf-8") as f2:
        text1 = f1.read().lower()
        text2 = f2.read().lower()
        freq1 = [(pair, text1.count(pair) / (len(text1) - 1)) for pair in pairs]
        freq2 = [(pair, text2.count(pair) / (len(text2) - 1)) for pair in pairs]
        diff = [(freq1[i][0], abs(freq1[i][1]-freq2[i][1])) for i in range(len(pairs))]
        return diff

diff_t1_g = difference("library/turgenev1.txt", "library/gogol.txt")
diff_t1_t2 = difference("library/turgenev1.txt", "library/turgenev2.txt")

max_diff_t1_g = max([diff[1] for diff in diff_t1_g])
max_diff_t1_t2 = max([diff[1] for diff in diff_t1_t2])

for i in range(len(diff_t1_g)):
    print((diff_t1_g[i][0]) + " " + str(diff_t1_g[i][1]) + " " + str(diff_t1_t2[i][1]))

print("max difference between turgenev1 and gogol: " + str(max_diff_t1_g))
print("max difference between turgenev1 and turgenev2: " + str(max_diff_t1_t2))
