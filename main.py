# main.py - Programın ana giriş noktası
# Komut satırından txt dosyası yolu alır ve işlemi başlatır

import sys
from word_counter import WordCounter

def main():
    # Kullanıcı txt dosyası yolunu komut satırından vermeli
    if len(sys.argv) != 2:
        print("Kullanım: python main.py <txt_dosyasi_yolu>")
        print("Örnek: python main.py test_input.txt")
        sys.exit(1)
    
    file_path = sys.argv[1]
    
    # WordCounter nesnesi oluştur ve işlemi başlat
    counter = WordCounter()
    counter.read_and_count(file_path)
    counter.print_sorted_output()

if __name__ == "__main__":
    main()