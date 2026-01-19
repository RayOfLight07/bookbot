

def get_num_words(text):
    lines = text.split("\n")
    count = 0
    for line in lines:
        words = line.split()
        count += len(words)
    return count

def get_num_char(text):
    char_counts = {}
    for char in text.lower():
        if char in char_counts:
            char_counts[char] += 1
        else:
            char_counts[char] = 1
    return char_counts

def sort_char_count(char_counts):
    char_counts_list = list(char_counts.items())
    
    def get_value(item):
        _, value = item
        return value
    
    char_counts_list.sort(key=get_value, reverse=True)
    return char_counts_list
        