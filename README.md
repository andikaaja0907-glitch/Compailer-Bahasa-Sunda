# Mini Compiler Bahasa Sunda

## Deskripsi Proyek

Mini Compiler Bahasa Sunda adalah proyek sederhana yang dibuat menggunakan Python untuk memahami konsep dasar compiler. Compiler ini menggunakan keyword berbahasa Sunda sebagai syntax utama.

Proyek ini mengimplementasikan beberapa tahapan utama compiler, yaitu:

* Grammar
* Lexer
* Parser
* Abstract Syntax Tree (AST)
* Semantic Analysis
* Code Generator

Tujuan utama proyek ini adalah untuk mempelajari bagaimana sebuah compiler bekerja dari tahap awal membaca source code hingga menghasilkan kode target.

---

## Keyword Bahasa Sunda

Berikut adalah keyword yang digunakan:

| Keyword Sunda | Fungsi                     |
| ------------- | -------------------------- |
| `tulis`       | Menampilkan output (print) |
| `angka`       | Deklarasi variabel numerik |
| `upami`       | Percabangan if             |
| `lamun`       | Percabangan else           |

Contoh mapping:

```text
print = tulis
if = upami
else = lamun
int = angka
```

---

## Struktur Project

```text
project/
│── lexeruas.py
│── parseruas.py
│── astuas.py
│── semanticuas.py
│── codegenuas.py
│── main.py
```

---

 Tahapan Compiler
 1. Grammar

Grammar digunakan untuk menentukan aturan syntax bahasa Sunda.

Contoh grammar:

```text
statement → TULIS STRING
statement → ANGKA ID = expression
statement → UPAMI condition
statement → LAMUN
expression → NUMBER
expression → ID
expression → expression + expression
condition → ID > NUMBER
condition → ID < NUMBER
condition → ID == NUMBER
```

---

2. Lexer

Lexer bertugas memecah source code menjadi token.

Contoh:

Input:

```text
angka umur = 20 + 5
```

Output token:

```text
(ANGKA, angka)
(ID, umur)
(EQUAL, =)
(NUMBER, 20)
(PLUS, +)
(NUMBER, 5)
```

---

### 3. Parser

Parser bertugas memvalidasi struktur syntax berdasarkan grammar dan membentuk AST.

---
4. AST (Abstract Syntax Tree)

AST digunakan untuk merepresentasikan struktur program dalam bentuk tree.

Contoh:

```text
umur = 20 + 5
```

AST:

```text
AssignNode
├── VariableNode(umur)
└── BinOpNode(+)
    ├── NumberNode(20)
    └── NumberNode(5)
```

---

 5. Semantic Analysis

Tahap ini digunakan untuk mengecek validitas variabel dan aturan semantik.

Contoh:

* Variabel harus dideklarasikan sebelum digunakan.
* Operasi harus sesuai dengan tipe data.

---
 6. Code Generator

Code generator mengubah AST menjadi kode Python.

Contoh:

Source code Sunda:

```text
tulis "Halo Dunya"
```

Generated code:

```python
print("Halo Dunya")
```

---

 Contoh Program

```text
angka umur = 20 + 5
upami umur > 17
tulis "anjeun tos dewasa"
```

Output generated code:

```python
umur = 20 + 5
if umur > 17:
print("anjeun tos dewasa")
```

---

 Cara Menjalankan

Pastikan Python sudah terinstall.

Jalankan file:

```bash
python main.py
```

---
 Tujuan Pembelajaran

Melalui proyek ini, saya mempelajari:

* Konsep dasar lexical analysis
* Parsing dan grammar
* Pembuatan AST
* Semantic checking
* Code generation
* Cara kerja compiler sederhana

---
 Author

Andika Sabriansyah
