import sqlite3
import tkinter as tk
import tkinter.messagebox as msg
from tkinter import ttk


def koneksi():
    """Membuat koneksi ke database SQLite."""
    con = sqlite3.connect("Figma.db")
    return con

def create_table():
    """Membuat tabel 'students' jika belum ada."""
    con = koneksi()
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT NOT NULL,
            Biologi INTEGER,
            Fisika INTEGER,
            Inggris INTEGER,
            PrediksiFakultas TEXT
        )
    """)
    con.commit()
    con.close()

def insertsiswa(Name, Biologi, Fisika, Inggris, PrediksiFakultas):
    """Menyisipkan data siswa baru ke dalam database."""
    con = koneksi()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO students (Name, Biologi, Fisika, Inggris, PrediksiFakultas) VALUES (?, ?, ?, ?, ?)",
        (Name, Biologi, Fisika, Inggris, PrediksiFakultas)
    )
    con.commit()
    rowid = cur.lastrowid
    con.close()
    return rowid

def readsiswa():
    """Membaca semua data siswa dari database, diurutkan berdasarkan ID."""
    con = koneksi()
    cur = con.cursor()
    cur.execute("SELECT ID, Name, Biologi, Fisika, Inggris, PrediksiFakultas FROM students ORDER BY ID")
    rows = cur.fetchall()
    con.close()
    return rows

def Prediksi_Fakultas(biologi, fisika, inggris):
    """Memberikan prediksi fakultas berdasarkan nilai tertinggi."""
    # Memperbaiki typo: "Fakultas  Kedokteran" (spasi ganda)
    if biologi >= fisika and biologi >= inggris:
        return "Fakultas Kedokteran"
    elif fisika >= biologi and fisika >= inggris:
        return "Fakultas Sains / Teknik"
    else:
        return "Fakultas Bahasa"

# Buat tabel saat aplikasi dimulai
create_table()

class Prediksisiswa(tk.Tk):
    # ERROR 1: Seharusnya __init__ (dua garis bawah)
    def __init__(self):
        # ERROR 2: Seharusnya __init__ (dua garis bawah)
        super().__init__()
        self.title("Prediksi Fakultas")
        self.configure(bg="#f0f2f5")
        self.geometry("1080x720") # Ukuran disesuaikan agar lebih lega

        # Frame untuk input, dibuat lebih rapi
        frm = tk.Frame(self, bg="#ffffff", padx=15, pady=15, relief=tk.RIDGE, borderwidth=2)
        frm.pack(padx=16, pady=12, fill="x")

        # --- Tata Letak Input Dibuat Rapi ---
        tk.Label(frm, text="Nama:", bg="#ffffff", font=("Inter", 10)).grid(row=0, column=0, sticky="w", pady=4)
        self.ent_name = tk.Entry(frm, width=30, font=("Inter", 10))
        self.ent_name.grid(row=0, column=1, sticky="w", padx=6, pady=6)

        tk.Label(frm, text="Biologi:", bg="#ffffff", font=("Inter", 10)).grid(row=1, column=0, sticky="w", pady=4)
        self.ent_biologi = tk.Entry(frm, width=30, font=("Inter", 10))
        self.ent_biologi.grid(row=1, column=1, sticky="w", padx=6, pady=6)

        tk.Label(frm, text="Fisika:", bg="#ffffff", font=("Inter", 10)).grid(row=2, column=0, sticky="w", pady=4)
        self.ent_fisika = tk.Entry(frm, width=30, font=("Inter", 10))
        self.ent_fisika.grid(row=2, column=1, sticky="w", padx=6, pady=6)

        tk.Label(frm, text="Inggris:", bg="#ffffff", font=("Inter", 10)).grid(row=3, column=0, sticky="w", pady=4)
        self.ent_inggris = tk.Entry(frm, width=30, font=("Inter", 10))
        self.ent_inggris.grid(row=3, column=1, sticky="w", padx=6, pady=6)

        # Frame untuk tombol
        btn_frame = tk.Frame(frm, bg="#ffffff")
        btn_frame.grid(row=4, column=0, columnspan=2, pady=10, sticky="w")
        
        self.btn_add = tk.Button(btn_frame, text="Submit", command=self.insertdata,
                                 bg="#007bff", fg="#ffffff", font=("Inter", 10, "bold"), width=12)
        self.btn_add.pack(side="left", padx=6)
        
        self.btn_refresh = tk.Button(btn_frame, text="Refresh", command=self.read_data,
                                     bg="#28a745", fg="#ffffff", font=("Inter", 10, "bold"), width=12)
        self.btn_refresh.pack(side="left", padx=6)
        
        # Tombol "Bersihkan" dihapus
        # self.btn_clear = tk.Button(btn_frame, text="Bersihkan", command=self.clear_inputs,
        #                             bg="#dc3545", fg="#ffffff", font=("Inter", 10, "bold"), width=12)
        # self.btn_clear.pack(side="left", padx=6)


        # --- Treeview untuk Menampilkan Data ---
        cols = ("ID", "Nama", "Biologi", "Fisika", "Inggris", "Prediksi Fakultas")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=15)
        
        style = ttk.Style()
        style.configure("Treeview.Heading", font=("Inter", 10, "bold"))
        style.configure("Treeview", font=("Inter", 10), rowheight=25)

        for col in cols:
            self.tree.heading(col, text=col)
            if col == "ID":
                self.tree.column(col, width=50, anchor="center")
            elif col == "Nama":
                self.tree.column(col, width=250, anchor="w") # Anchor 'w' (west) untuk nama
            elif col == "Prediksi Fakultas":
                self.tree.column(col, width=200, anchor="center")
            else:
                self.tree.column(col, width=100, anchor="center")
                
        self.tree.pack(padx=16, pady=(0,12), fill="both", expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)

        self.read_data()

    def validate_inputs(self):
        """Memvalidasi semua input sebelum disimpan."""
        nama = self.ent_name.get().strip()
        try:
            # Mengambil nilai, jika kosong akan dianggap 0
            bio_str = self.ent_biologi.get() or "0"
            fis_str = self.ent_fisika.get() or "0"
            ing_str = self.ent_inggris.get() or "0"

            bio = int(bio_str)
            fis = int(fis_str)
            ing = int(ing_str)
            
            # validasi 0-100
            if not (0 <= bio <= 100 and 0 <= fis <= 100 and 0 <= ing <= 100):
                msg.showerror("Error", "Nilai harus antara 0 sampai 100")
                return None
        except ValueError:
            msg.showerror("Error", "Nilai harus berupa angka.")
            return None
            
        if not nama:
            msg.showwarning("Peringatan", "Nama tidak boleh kosong")
            return None
            
        return nama, bio, fis, ing

    def insertdata(self):
        """Mengambil data dari input, memvalidasi, dan menyimpannya."""
        val = self.validate_inputs()
        if not val:
            return
            
        nama, bio, fis, ing = val
        fakultas = Prediksi_Fakultas(bio, fis, ing)
        try:
            new_id = insertsiswa(nama, bio, fis, ing, fakultas)
            msg.showinfo("Sukses", f"Data disimpan! Prediksi: {fakultas}")
            self.read_data()
            self.clear_inputs()
        except Exception as e:
            msg.showerror("DB Error", str(e))

    def read_data(self):
        """Membaca data dari database dan menampilkannya di treeview."""
        for row in self.tree.get_children():
            self.tree.delete(row)
        try:
            rows = readsiswa()
            for r in rows:
                self.tree.insert("", tk.END, values=r)
        except Exception as e:
            msg.showerror("DB Error", str(e))

    def clear_inputs(self):
        """Membersihkan semua field input."""
        self.ent_name.delete(0, tk.END)
        self.ent_biologi.delete(0, tk.END)
        self.ent_fisika.delete(0, tk.END)
        self.ent_inggris.delete(0, tk.END)
        self.ent_name.focus()

    def on_tree_select(self, event):
        """Mengisi field input saat item di treeview dipilih."""
        sel = self.tree.selection()
        if not sel:
            return
            
        item = self.tree.item(sel[0])
        # Unpacking 6 nilai dari treeview
        _, nama, bio, fis, ing, _ = item["values"]

     
        
        self.ent_name.insert(0, nama)
        self.ent_biologi.insert(0, str(bio))
        self.ent_fisika.insert(0, str(fis))
        self.ent_inggris.insert(0, str(ing))


if __name__ == "__main__":
    app = Prediksisiswa()
    app.mainloop()