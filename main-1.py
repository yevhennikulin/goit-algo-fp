class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def print_list(self):
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements))

    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def insertion_sort(self):
        if not self.head or not self.head.next:
            return
        
        sorted_head = None
        current = self.head
        
        while current:
            next_node = current.next
            sorted_head = self._sorted_insert(sorted_head, current)
            current = next_node
        
        self.head = sorted_head

    def _sorted_insert(self, sorted_head, new_node):
        if not sorted_head or sorted_head.data >= new_node.data:
            new_node.next = sorted_head
            return new_node
        
        current = sorted_head
        while current.next and current.next.data < new_node.data:
            current = current.next
        
        new_node.next = current.next
        current.next = new_node
        return sorted_head


def merge_sorted_lists(list1, list2):
    dummy = Node(0)
    tail = dummy
    
    current1 = list1.head
    current2 = list2.head
    
    while current1 and current2:
        if current1.data <= current2.data:
            tail.next = current1
            current1 = current1.next
        else:
            tail.next = current2
            current2 = current2.next
        tail = tail.next
    
    if current1:
        tail.next = current1
    if current2:
        tail.next = current2
    
    merged_list = LinkedList()
    merged_list.head = dummy.next
    return merged_list


if __name__ == "__main__":
    print("Тест 1: Реверсування списку")
    ll1 = LinkedList()
    for i in [1, 2, 3, 4, 5]:
        ll1.append(i)
    print("Оригінальний список:")
    ll1.print_list()
    ll1.reverse()
    print("Реверсований список:")
    ll1.print_list()
    
    print("\nТест 2: Сортування списку")
    ll2 = LinkedList()
    for i in [5, 2, 8, 1, 9, 3]:
        ll2.append(i)
    print("До сротування:")
    ll2.print_list()
    ll2.insertion_sort()
    print("Після сортування:")
    ll2.print_list()
    
    print("\nТест 3: Об'єднання двох відсортованих списків")
    ll3 = LinkedList()
    for i in [1, 3, 5, 7]:
        ll3.append(i)
    ll4 = LinkedList()
    for i in [2, 4, 6, 8]:
        ll4.append(i)
    print("Перший список:")
    ll3.print_list()
    print("Другий список:")
    ll4.print_list()
    merged = merge_sorted_lists(ll3, ll4)
    print("Об'єднаний список:")
    merged.print_list()

