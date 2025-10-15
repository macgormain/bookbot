def count_words(file_contents):
    words = str(file_contents).split()
    num_words = 0
    for i in words:
        num_words += 1
    return num_words

def char_count(file_contents):
    text = str(file_contents).lower()
    count = {}
    for i in text:
        if i in count:
            count[i] += 1
        else:
            count[i] = 1

    return count

def sort_on(item):
    return item["num"]

def build_sorted_char_list(counts):
    rows = []
    for c, n in counts.items():
        if c.isalpha():
            rows.append({"char": c, "num": n})
    rows.sort(reverse=True, key=sort_on)
    return rows

