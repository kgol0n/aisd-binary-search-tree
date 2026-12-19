"""Ćwiczenie 12 – Drzewa binarne i BST

1. Zacznij od zadania 1 w klasie BinaryNode. Zadanie 2 znajdziesz
   w BinarySearchTree. W zadaniu 3 wróć do BinaryNode.
2. W każdej metodzie zastąp pass własnym kodem. Zachowaj nazwy metod i pól.
3. Uruchom plik i porównaj wynik z komentarzami w main().
4. Gdy skończysz kolejne zadanie, zwiększ numer etapu w main().

Instrukcja pass nic nie robi. Dopóki nie uzupełnisz metody, która ma
zwracać wynik, Python zwróci z niej None. To normalne w pustym szablonie.
"""


class BinaryNode:
    # ZADANIE 1 – Węzeł drzewa binarnego

    def __init__(self, value):
        self.value = value
        self.left_child = None
        self.right_child = None
        

    def is_leaf(self):
        if self.left_child is not None or self.right_child is not None:
            return False
        else:
            return True
        

    # ZADANIE 3 – Trzy rekurencyjne przejścia
    # Parametr visit oznacza funkcję, którą otrzymasz w wywołaniu metody.
    # W main() przekazujemy print, więc visit(self.value) wypisze wartość.
    # Przekazuj tę samą funkcję dalej przy każdym wywołaniu rekurencyjnym.
    # Zastanów się, jak sprawdzić, czy możesz zejść do danego dziecka.

    def traverse_pre_order(self, visit):
        visit(self.value)
        if self.left_child is not None:
            self.left_child.traverse_pre_order(visit)
        if self.right_child is not None:
            self.right_child.traverse_pre_order(visit)

    def traverse_in_order(self, visit):
        if self.left_child is not None:
            self.left_child.traverse_in_order(visit)
        visit(self.value)
        if self.right_child is not None:
            self.right_child.traverse_in_order(visit)

    def traverse_post_order(self, visit):
        if self.left_child is not None:
            self.left_child.traverse_post_order(visit)
        if self.right_child is not None:
            self.right_child.traverse_post_order(visit)
        visit(self.value)


class BinarySearchTree:
    # ZADANIE 2 – Budowa, wyszukiwanie i wyświetlanie BST

    def __init__(self):
        self.root = None

    def insert(self, value):

        self.root = self._insert(self.root, value)

    def _insert(self, node, value):
        if node is None: # przypadek, gdy drzewo jest puste
            return BinaryNode(value)
        elif value > node.value: # wieksze ida na prawo, mniejsze na lewo
            node.right_child = self._insert(node.right_child, value)
        elif value < node.value:
            node.left_child = self._insert(node.left_child, value)
        return node # ignorowanie duplikatów

    def contains(self, value):
        current = self.root
        while current is not None:
            if value == current.value:
                return True
            elif value < current.value:
                current = current.left_child # idziemy na lewo
            else:
                current = current.right_child
        return False
    def show(self):
        if self.root is None:
            print("Drzewo jest puste.")
            return
        self._show(self.root, "", "Korzeń")

    def _show(self, node, indent, label):
        if node is None:
            return
        print(f"{indent}{label}: {node.value}")
        self._show(node.left_child, indent + "    ", "L")
        self._show(node.right_child, indent + "    ", "P")

    # ZADANIE 4 – Usuwanie węzła z BST

    def remove(self, value):
        self.root = self._remove(self.root, value)

    def _remove(self, node, value):
        if node is None: # przypadek pustego drzewa
            return None

        if value < node.value: # idziemy w lewo
            node.left_child = self._remove(node.left_child, value)
        elif value > node.value: # idziemy w prawo
            node.right_child = self._remove(node.right_child, value)
        else:
            # bezdzietne drzewo
            if node.left_child is None and node.right_child is None: 
                return None
            # jedno dziecko
            if node.left_child is None:
                return node.right_child
            if node.right_child is None:
                return node.left_child
            
            # dwoje dzieci
            min_node = node.right_child
            while min_node.left_child is not None:
                min_node = min_node.left_child

            node.value = min_node.value
            node.right_child = self._remove(node.right_child, min_node.value)

        return node



def main():
    # Wpisz numer ostatniego ukończonego zadania (1, 2, 3 lub 4).
    # Każdy etap uruchamia również testy wcześniejszych zadań.
    etap = 4

    print("1. Czy węzeł jest liściem?")
    node = BinaryNode(30)
    print("Bez dzieci:", node.is_leaf())          # Bez dzieci: True
    node.left_child = BinaryNode(20)
    print("Z lewym dzieckiem:", node.is_leaf())  # Z lewym dzieckiem: False

    node = BinaryNode(30)
    node.right_child = BinaryNode(40)
    print("Z prawym dzieckiem:", node.is_leaf())  # Z prawym dzieckiem: False

    if etap < 2:
        return

    print("\n2. Budowa i wyszukiwanie")
    tree = BinarySearchTree()
    tree.show()  # Puste drzewo

    values = [50, 30, 70, 20, 40, 60]
    for value in values:
        tree.insert(value)

    tree.insert(30)  # Próba dodania duplikatu. Węzeł 30 ma wystąpić tylko raz.
    tree.show()
    # Korzeń: 50
    #     L: 30
    #         L: 20
    #         P: 40
    #     P: 70
    #         L: 60

    print("contains(40):", tree.contains(40))  # contains(40): True
    print("contains(45):", tree.contains(45))  # contains(45): False

    if etap < 3:
        return

    print("\n3. Przejścia drzewa")
    # Dla czytelności wyniki w komentarzach zapisano w jednym wierszu.
    # W konsoli print wypisze każdą liczbę w osobnym wierszu.
    print("Preorder:")
    tree.root.traverse_pre_order(print)   # 50 30 20 40 70 60

    print("Inorder:")
    tree.root.traverse_in_order(print)    # 20 30 40 50 60 70

    print("Postorder:")
    tree.root.traverse_post_order(print)  # 20 40 30 60 70 50

    if etap < 4:
        return

    print("\n4. Usuwanie")
    # Każdą próbę zaczynamy od tego samego drzewa z zadania 2.
    for removed in [20, 70, 50, 45]:
        tree = BinarySearchTree()
        for value in values:
            tree.insert(value)

        print(f"Po remove({removed}):")
        tree.remove(removed)
        tree.show()

    # Po remove(20):
    # Korzeń: 50
    #     L: 30
    #         P: 40
    #     P: 70
    #         L: 60

    # Po remove(70):
    # Korzeń: 50
    #     L: 30
    #         L: 20
    #         P: 40
    #     P: 60

    # Po remove(50):
    # Korzeń: 60
    #     L: 30
    #         L: 20
    #         P: 40
    #     P: 70

    # Po remove(45):
    # Korzeń: 50
    #     L: 30
    #         L: 20
    #         P: 40
    #     P: 70
    #         L: 60


if __name__ == "__main__":
    main()
