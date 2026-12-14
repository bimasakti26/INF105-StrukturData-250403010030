class BSTNode:
    """Representasi satu simpul pada Binary Search Tree di memori Heap."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """Implementasi Binary Search Tree (BST) Kustom dari Nol."""

    def __init__(self):
        self.root = None

    def insert(self, key):
        """Antarmuka publik untuk menyisipkan kunci baru ke BST."""
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)
        return node

    def search(self, key):
        """Mencari apakah kunci ada di dalam BST. Mengembalikan True/False."""
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None:
            return False
        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    def inorder_traversal(self):
        """Mengembalikan daftar kunci terurut ascending (L-N-R)."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

    def find_min_node(self, node):
        """Mencari simpul dengan nilai kunci terkecil pada suatu subtree."""
        current = node
        while current is not None and current.left is not None:
            current = current.left
        return current

    def delete(self, key):
        """Antarmuka publik untuk menghapus simpul berdasarkan kunci."""
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        if node is None:
            return None

        # 1. Telusuri posisi simpul yang akan dihapus
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
            # Simpul ditemukan! Tangani 3 kasus penghapusan:
            # Kasus 1 (0 anak) & Kasus 2 (1 anak kanan)
            if node.left is None:
                return node.right
            # Kasus 2 (1 anak kiri)
            elif node.right is None:
                return node.left

            # Kasus 3 (2 anak): Cari In-Order Successor di subtree kanan
            successor = self.find_min_node(node.right)
            node.key = successor.key
            node.right = self._delete_recursive(node.right, successor.key)

        return node

    def get_height(self, node):
        """Menghitung tinggi pohon (jumlah edge terpanjang). Kosong = -1."""
        if node is None:
            return -1
        return 1 + max(self.get_height(node.left), self.get_height(node.right))

    def get_balance_factor(self, node):
        """Menghitung Balance Factor AVL: Height(Left) - Height(Right)."""
        if node is None:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)


# ==========================================
# FUNGSI ROTASI AVL TREE
# ==========================================
def right_rotate(z):
    """Melakukan Single Right Rotation untuk mengatasi kasus Left-Left (LL)."""
    y = z.left
    t3 = y.right

    # Lakukan rotasi pointer
    y.right = z
    z.left = t3
    return y


def left_rotate(z):
    """Melakukan Single Left Rotation untuk mengatasi kasus Right-Right (RR)."""
    y = z.right
    t2 = y.left

    # Lakukan rotasi pointer
    y.left = z
    z.right = t2
    return y


if __name__ == "__main__":
    print("=== TUGAS 1: INSERT, SEARCH, & IN-ORDER TRAVERSAL ===")
    bst = BinarySearchTree()
    data_awal = [50, 30, 70, 20, 40, 60, 80]
    for angka in data_awal:
        bst.insert(angka)

    print(f"Data dimasukkan : {data_awal}")
    print(f"In-Order Output : {bst.inorder_traversal()}")
    print(f"Cari 40         : {bst.search(40)}")
    print(f"Cari 99         : {bst.search(99)}\n")

    print("=== TUGAS 2: OPERASI DELETE (3 KASUS BATAS) ===")
    # Kasus 1: Hapus 20 (Leaf Node)
    bst.delete(20)
    print(f"Setelah hapus 20 (0 anak) : {bst.inorder_traversal()}")

    # Kasus 2: Hapus 30 (1 Anak)
    bst.delete(30)
    print(f"Setelah hapus 30 (1 anak) : {bst.inorder_traversal()}")

    # Kasus 3: Hapus 50 (2 Anak - Root Utama)
    bst.delete(50)
    print(f"Setelah hapus 50 (2 anak) : {bst.inorder_traversal()}")
    print(f"Root baru setelah hapus 50: {bst.root.key}\n")

    print("=== TUGAS 3: SKEWED BST VS BALANCED BST & ROTASI AVL ===")
    bst_balanced = BinarySearchTree()
    for angka in [40, 20, 60, 10, 30, 50, 70]:
        bst_balanced.insert(angka)

    print("[Balanced BST]")
    print(f"Tinggi Pohon   : {bst_balanced.get_height(bst_balanced.root)}")
    print(f"Balance Factor : {bst_balanced.get_balance_factor(bst_balanced.root)}")

    bst_skewed = BinarySearchTree()
    for angka in [10, 20, 30, 40, 50, 60, 70]:
        bst_skewed.insert(angka)

    print("\n[Skewed BST - Sebelum Rotasi]")
    print(f"Tinggi Pohon   : {bst_skewed.get_height(bst_skewed.root)}")
    print(f"Balance Factor : {bst_skewed.get_balance_factor(bst_skewed.root)}")

    # Simulasi rotasi kiri beruntun untuk menyeimbangkan rantai skewed (10..70)
    bst_skewed.root.right.right.right.right = left_rotate(
        bst_skewed.root.right.right.right.right
    )
    bst_skewed.root.right.right = left_rotate(
        bst_skewed.root.right.right
    )
    bst_skewed.root.right.right.right = left_rotate(
        bst_skewed.root.right.right.right)