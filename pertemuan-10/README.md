# Praktikum 10: Implementasi Binary Search Tree (BST) Kustom & Simulasi Balanced Trees (AVL Rotation)

* **Nama:** Bimasakti Dava Kevinnatha
* **NIM:** 250403010030
* **Kelas:** [Isi Kelas Anda]
* **Mata Kuliah:** INF 105 Struktur Data

---

## Hasil Eksekusi Program & Unit Test

### 1. Eksekusi `praktikum_10.py`
![Screenshot Praktikum 10](pertemuan-10/IMG_8160.jpeg)

### 2. Eksekusi `unittest` (`test_praktikum_10.py`)
![Screenshot Unit Test](pertemuan-10/IMG_8161.jpeg)

---

## Jawaban Pertanyaan Analisis

### Analisis 1: Mengapa `inorder_traversal()` pada BST selalu menghasilkan urutan *ascending*?
Operasi `inorder_traversal()` menelusuri simpul dengan pola **Left $\rightarrow$ Node $\rightarrow$ Right (L-N-R)**. Sementara itu, aturan invarian dasar Binary Search Tree menjamin bahwa untuk setiap simpul $N$:
1. Seluruh kunci pada *subtree* kiri memiliki nilai lebih kecil dari $N$ ($\text{Left} < N$).
2. Seluruh kunci pada *subtree* kanan memiliki nilai lebih besar dari $N$ ($\text{Right} > N$).

Karena penelusuran selalu mengunjungi seluruh *subtree* kiri terlebih dahulu sebelum mencetak simpul induk ($N$), lalu dilanjutkan ke seluruh *subtree* kanan secara rekursif dari level terbawah hingga teratas, maka elemen pasti terkunjungi secara berurutan dari nilai paling kecil hingga paling besar (*ascending*), bagaimanapun urutan data tersebut disisipkan di awal.

---

### Analisis 2: Letak *In-Order Predecessor* dan alasan validitas properti BST tetap terjaga
* **Letak *In-Order Predecessor*:** Berada pada simpul dengan **nilai kunci terbesar di *subtree* kiri** dari simpul yang akan dihapus (dapat dicari dengan melangkah sekali ke `node.left`, lalu menelusuri pointer `.right` terus-menerus hingga menemukan simpul paling kanan).
* **Alasan Validitas BST Tetap Terjaga:**
  * *In-Order Predecessor* merupakan nilai maksimum di *subtree* kiri, sehingga nilainya pasti **lebih besar dari semua elemen lain di *subtree* kiri**, namun tetap **lebih kecil dari semua elemen di *subtree* kanan**.
  * Sebaliknya, *In-Order Successor* merupakan nilai minimum di *subtree* kanan, sehingga nilainya pasti **lebih besar dari semua elemen di *subtree* kiri**, namun tetap **lebih kecil dari semua elemen lain di *subtree* kanan**.
  * Dengan demikian, mengganti kunci simpul yang dihapus dengan salah satu dari kedua kandidat tersebut tidak akan melanggar aturan ketidaksamaan $\text{Left} < \text{Node} < \text{Right}$.

---

### Analisis 3: Mengapa `std::map` (C++) dan `TreeMap` (Java) memilih Red-Black Tree dibanding AVL Tree?
Meskipun AVL Tree memiliki keseimbangan yang lebih ketat (selisih tinggi maksimal 1) sehingga operasi pencarian (*lookup*) sedikit lebih cepat dibandingkan Red-Black Tree, pustaka standar seperti `std::map` dan `TreeMap` lebih memilih **Red-Black Tree** karena efisiensi operasi modifikasi data (*insert* dan *delete*):
1. **Biaya Rotasi Lebih Rendah:** Pada AVL Tree, satu kali operasi penghapusan (*delete*) dapat memicu rotasi berantai (*cascading rotations*) hingga $O(\log N)$ dari titik penghapusan sampai ke *root* untuk memperbaiki *Balance Factor*. Sebaliknya, Red-Black Tree menjamin proses penyeimbangan ulang hanya membutuhkan maksimal **2 kali rotasi** untuk *insert* dan **3 kali rotasi** untuk *delete* ($O(1)$ rotasi).
