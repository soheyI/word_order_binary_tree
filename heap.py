# heap.py - Proje 3 için Özel İkili Heap Yapısı
# 2 anahtarlı heap: İlk harf (A-Z) ve frekans (çok geçen önce)

class HeapNode:
    def __init__(self, word, count=1):
        self.word = word
        self.count = count
        self.first_letter = word[0].upper() if word else ''


class CustomHeap:
    def __init__(self):
        self.heap = []  # Array tabanlı binary heap

    def _parent(self, i):
        """Üst düğümün indeksini bulur"""
        return (i - 1) // 2

    def _left_child(self, i):
        """Sol çocuk indeksini bulur"""
        return 2 * i + 1

    def _right_child(self, i):
        """Sağ çocuk indeksini bulur"""
        return 2 * i + 2

    def _should_swap(self, i, j):
        """İki node'u proje kurallarına göre karşılaştırır"""
        node1 = self.heap[i]
        node2 = self.heap[j]
        
        # 1. Anahtar: İlk harf A'dan Z'ye
        if node1.first_letter != node2.first_letter:
            return node1.first_letter < node2.first_letter
        
        # 2. Anahtar: Frekans büyük olan önce
        if node1.count != node2.count:
            return node1.count > node2.count
        
        # 3. Frekans eşitse alfabetik sıra (daha stabil)
        return node1.word.lower() < node2.word.lower()

    def _swap(self, i, j):
        """İki elemanı yer değiştirir"""
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def _heapify_up(self, i):
        """Yukarı doğru heap özelliğini sağlar"""
        while i > 0:
            parent = self._parent(i)
            if self._should_swap(i, parent):
                self._swap(i, parent)
                i = parent
            else:
                break

    def _heapify_down(self, i):
        """Aşağı doğru heap özelliğini sağlar"""
        size = len(self.heap)
        while True:
            left = self._left_child(i)
            right = self._right_child(i)
            smallest = i

            if left < size and self._should_swap(left, smallest):
                smallest = left
            if right < size and self._should_swap(right, smallest):
                smallest = right

            if smallest != i:
                self._swap(i, smallest)
                i = smallest
            else:
                break

    def insert(self, word):
        """Yeni kelime ekler veya varsa sayısını artırır"""
        for i, node in enumerate(self.heap):
            if node.word.lower() == word.lower():
                self.heap[i].count += 1
                self._heapify_up(i)
                return
        
        # Yeni kelime
        new_node = HeapNode(word)
        self.heap.append(new_node)
        self._heapify_up(len(self.heap) - 1)

    def get_all_sorted(self):
        """Heap'teki tüm elemanları istenen sırada döndürür (heap bozulmadan)"""
        import copy
        temp_heap = copy.deepcopy(self.heap)
        result = []
        
        while temp_heap:
            result.append(temp_heap[0])
            temp_heap[0] = temp_heap[-1]
            temp_heap.pop()
            if temp_heap:
                self._heapify_down_temp(temp_heap, 0)
        
        return result

    def _heapify_down_temp(self, temp_heap, i):
        """Geçici heap için heapify_down"""
        size = len(temp_heap)
        while True:
            left = 2 * i + 1
            right = 2 * i + 2
            smallest = i

            if left < size and self._should_swap_temp(temp_heap, left, smallest):
                smallest = left
            if right < size and self._should_swap_temp(temp_heap, right, smallest):
                smallest = right

            if smallest != i:
                temp_heap[i], temp_heap[smallest] = temp_heap[smallest], temp_heap[i]
                i = smallest
            else:
                break

    def _should_swap_temp(self, temp_heap, i, j):
        """Geçici heap için karşılaştırma"""
        node1 = temp_heap[i]
        node2 = temp_heap[j]
        if node1.first_letter != node2.first_letter:
            return node1.first_letter < node2.first_letter
        if node1.count != node2.count:
            return node1.count > node2.count
        return node1.word.lower() < node2.word.lower()