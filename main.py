
import sys
from stats import get_num_words, get_num_char, sort_char_count


def get_book_text(file_path):
    # open file using file path
    with open(file_path) as f:
        # read file content 
        file_contents = f.read()
        # return file content
        return file_contents


    
    
    
def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    print("============ BOOKBOT ============")
    
    print(f"Analyzing book found at books/{book_path}.txt...")
    
    book_text = get_book_text(book_path)
    
    print("----------- Word Count ----------")
    num_words = get_num_words(book_text)
    print(f"Found {num_words} total words")
    
    char_counts = get_num_char(book_text)
    sorted_char_counts_list = sort_char_count(char_counts)
    print("--------- Character Count -------")
    for char, count in sorted_char_counts_list:
        if char.isalpha():
            print(f"{char}: {count}")
            
    print("============= END ===============")
    
main()

   
    