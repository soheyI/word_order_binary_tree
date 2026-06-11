# word_counter.py - Kelime sayma ve dosya okuma işlemleri

import re
from heap import CustomHeap

class WordCounter:
    def __init__(self):
        self.heap = CustomHeap()

    def read_and_count(self, file_path):
        """Verilen txt dosyasını okur ve heap'e ekler"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                text = file.read()
                
                # Sadece harf içeren kelimeleri al (Türkçe destekli)
                words = re.findall(r'\b[a-zA-ZçÇğĞıİöÖşŞüÜ]+\b', text)
                
                for word in words:
                    if word.strip():
                        self.heap.insert(word)
                        
            print(f"Dosya başarıyla okundu: {file_path}")
            print(f"Toplam kelime sayısı: {len(words)}")
            
        except FileNotFoundError:
            print(f"Hata: Dosya bulunamadı -> {file_path}")
        except Exception as e:
            print(f"Dosya okuma hatası: {e}")

    def print_sorted_output(self):
        """Heap'teki kelimeleri istenen formatta yazdırır"""
        sorted_nodes = self.heap.get_all_sorted()
        
        if not sorted_nodes:
            print("Hiç kelime bulunamadı.")
            return
        
        current_letter = None
        
        for node in sorted_nodes:
            if node.first_letter != current_letter:
                current_letter = node.first_letter
                print(f"\n{current_letter}:")
            
            print(f"   {node.word} ({node.count})")