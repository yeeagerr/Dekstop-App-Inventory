import customtkinter as ctk
from PIL import Image
from types import SimpleNamespace
from datetime import datetime
from tkinter import messagebox

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

from database import Database
from models.kategori import Kategori
from models.user import User
from models.barang import Barang
from models.peminjaman import Peminjaman
from models.peminjaman_detail import PeminjamanDetail
from models.log_barang import LogBarang
from auth import Auth
from models.dashboard import Dashboard

# Inisialisasi Database
db = Database()

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Warehouse Management System")
        self.geometry("900x600")
        self.configure(fg_color="white")
        
        self.current_user = None
        self.carousel_timer = None  

        self.main_container = ctk.CTkFrame(self, corner_radius=0, fg_color="white")
        self.main_container.pack(fill="both", expand=True)

        # Ganti path gambar ini sesuai dengan file yang ada di folder assets kamu
        self.carousel_images = [
            "./assets/img/mask.png",   
            "./assets/img/image2.png",
            "./assets/img/image3.png",
        ]

        self.carousel_index = 0
        self.carousel_ctk_images = []

        # Load images (pake try-except biar gak crash kalau gambar gak ada)
        try:
            for path in self.carousel_images:
                img = ctk.CTkImage(
                    light_image=Image.open(path),
                    dark_image=Image.open(path),
                    size=(400, 600)
                )
                self.carousel_ctk_images.append(img)
        except Exception as e:
            print(f"Warning: Gagal load gambar carousel. {e}")

        self.show_login()

    def carousel_next_auto(self):
        """Fungsi untuk ganti gambar carousel otomatis"""
        # Cek apakah widget label_sidebar masih ada
        if not hasattr(self, 'label_sidebar') or not self.label_sidebar.winfo_exists():
            return

        if self.carousel_ctk_images:
            self.carousel_index = (self.carousel_index + 1) % len(self.carousel_ctk_images)
            self.label_sidebar.configure(image=self.carousel_ctk_images[self.carousel_index])
            
            self.carousel_timer = self.after(4000, self.carousel_next_auto)

    def clear_main_frame(self):
        if self.carousel_timer:
            try:
                self.after_cancel(self.carousel_timer)
            except ValueError:
                pass
            self.carousel_timer = None

        #  Hapus semua widget
        for widget in self.main_container.winfo_children():
            widget.destroy()

    def setup_login_register_layout(self):
        self.sidebar = ctk.CTkFrame(self.main_container, width=300, corner_radius=0, fg_color="#F0F0F0")
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        initial_img = self.carousel_ctk_images[0] if self.carousel_ctk_images else None
        self.label_sidebar = ctk.CTkLabel(self.sidebar, text="", image=initial_img)
        self.label_sidebar.place(relx=0.5, rely=0.5, anchor="center")

        # Jalankan timer hanya jika ada gambar
        if self.carousel_ctk_images:
            self.carousel_timer = self.after(3000, self.carousel_next_auto)

        self.main = ctk.CTkFrame(self.main_container, corner_radius=0, fg_color="white")
        self.main.pack(side="right", fill="both", expand=True)

    def get_entry_style(self):
        return {
            "height": 50,
            "width": 360,
            "border_width": 2,
            "corner_radius": 12,          
            "fg_color": "#FAFAFA",         
            "text_color": "#333333",
            "placeholder_text_color": "#A0A0A0",
            "border_color": "#E0E0E0"     
        }

    # --- LOGIN SCREEN ---
    def show_login(self):
        self.clear_main_frame()
        self.setup_login_register_layout()

        form_frame = ctk.CTkFrame(self.main, fg_color="transparent")
        form_frame.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(form_frame, text="Welcome Back!", font=("Roboto Medium", 32)).pack(pady=(0, 5))
        ctk.CTkLabel(form_frame, text="Please enter your details to sign in", font=("Roboto", 14), text_color="gray").pack(pady=(0, 30))

        entry_style = self.get_entry_style()

        self.email_login = ctk.CTkEntry(form_frame, placeholder_text="Email Address", **entry_style)
        self.email_login.pack(pady=(0, 15))

        self.password_login = ctk.CTkEntry(form_frame, placeholder_text="Password", show="●", **entry_style)
        self.password_login.pack(pady=(0, 25))

        self.btn_login = ctk.CTkButton(
            form_frame, text="Sign In", font=("Roboto Medium", 15),
            height=50, width=360, corner_radius=12, fg_color="#152768", hover_color="#444444",
            command=self.handle_login
        )
        self.btn_login.pack(pady=(0, 15))
        
        self.btn_register_redirect = ctk.CTkButton(
            form_frame, text="Don't have an account? Sign up", font=("Roboto", 13),
            height=30, width=360, fg_color="transparent", text_color="#555555", hover=False,
            command=self.show_register
        )
        self.btn_register_redirect.pack(pady=(0, 0))
        
        self.status_label_login = ctk.CTkLabel(form_frame, text="", text_color="#E74C3C", font=("Roboto", 12))
        self.status_label_login.pack(pady=(10, 0))

    # --- REGISTER SCREEN ---
    def show_register(self):
        self.clear_main_frame()
        self.setup_login_register_layout()

        form_frame = ctk.CTkFrame(self.main, fg_color="transparent")
        form_frame.place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(form_frame, text="Create Account", font=("Roboto Medium", 32)).pack(pady=(0, 5))
        ctk.CTkLabel(form_frame, text="Join us and start your journey", font=("Roboto", 14), text_color="gray").pack(pady=(0, 25))

        entry_style = self.get_entry_style()

        name_frame = ctk.CTkFrame(form_frame, fg_color="transparent")
        name_frame.pack(pady=(0, 15), fill="x")

        half_style = entry_style.copy()
        half_style["width"] = 175 

        self.first_name = ctk.CTkEntry(name_frame, placeholder_text="First Name", **half_style)
        self.first_name.pack(side="left")

        self.last_name = ctk.CTkEntry(name_frame, placeholder_text="Last Name", **half_style)
        self.last_name.pack(side="right")

        self.email_register = ctk.CTkEntry(form_frame, placeholder_text="Email Address", **entry_style)
        self.email_register.pack(pady=(0, 15))

        self.username = ctk.CTkEntry(form_frame, placeholder_text="Username (Display Name)", **entry_style)
        self.username.pack(pady=(0, 15))

        self.password_register = ctk.CTkEntry(form_frame, placeholder_text="Password", show="●", **entry_style)
        self.password_register.pack(pady=(0, 15))

        self.checkbox = ctk.CTkCheckBox(
            form_frame, text="I agree to the Terms & Conditions", font=("Roboto", 12),
            corner_radius=6, border_width=2, fg_color="#2B2B2B", checkmark_color="white"
        )
        self.checkbox.pack(pady=(5, 20), anchor="w", padx=5)

        self.btn_register = ctk.CTkButton(
            form_frame, text="Sign Up", font=("Roboto Medium", 15),
            height=50, width=360, corner_radius=12, fg_color="#152768", hover_color="#444444",
            command=self.handle_register
        )
        self.btn_register.pack(pady=(0, 15))
        
        self.btn_login_redirect = ctk.CTkButton(
            form_frame, text="Already have an account? Sign in", font=("Roboto", 13),
            height=30, width=360, fg_color="transparent", text_color="#555555", hover=False,
            command=self.show_login
        )
        self.btn_login_redirect.pack(pady=(0, 0))
        
        self.status_label_register = ctk.CTkLabel(form_frame, text="", text_color="#E74C3C", font=("Roboto", 12))
        self.status_label_register.pack(pady=(10, 0))

    # --- HANDLERS ---
    def handle_login(self):
        auth = Auth(self.email_login, self.password_login)
        findUser = auth.login_action(db)

        if findUser:
            # Pastikan dictionary dari database diubah jadi object agar bisa diakses .fullname dll
            self.current_user = SimpleNamespace(**findUser)
            self.status_label_login.configure(text="Login berhasil!", text_color="green")
            self.after(1000, self.show_dashboard)
        else:
            self.status_label_login.configure(text="Email atau password salah!")

    def handle_register(self):
        first = self.first_name.get()
        last = self.last_name.get()
        email = self.email_register.get()
        password = self.password_register.get()
        username = self.username.get()

        if not all([first, last, email, password, username]):
            self.status_label_register.configure(text="Semua field harus diisi!")
            return
            
        if not self.checkbox.get():
            self.status_label_register.configure(text="Harus menyetujui persyaratan!")
            return

        fullname = f"{first} {last}"

        try:
            user = User(username=username, password=password, fullname=fullname, email=email)
            result = user.create(db)
            print("DEBUG = = = = = ", result)
            if result[0] == True:
                self.status_label_register.configure(text="Registrasi berhasil!", text_color="green")
                self.after(2000, self.show_login)
            else:
                self.status_label_register.configure(text="Registrasi gagal! Email mungkin sudah terdaftar.")
        except Exception as e:
            self.status_label_register.configure(text=f"Error: {str(e)}")

    def show_dashboard(self):
        self.clear_main_frame()
        
        dashboard_container = ctk.CTkFrame(self.main_container, corner_radius=0, fg_color="white")
        dashboard_container.pack(fill="both", expand=True)


        navbar = ctk.CTkFrame(dashboard_container, height=60, fg_color="#021248", corner_radius=0)
        navbar.pack(fill="x", side="top")

        navbar.pack_propagate(False)

        navbar_title = ctk.CTkLabel(
            navbar,
            text="Dashboard",
            font=("Arial", 20, "bold"),
            text_color="white"
        )
        navbar_title.pack(side="left", padx=20)

  
        sidebar_dashboard = ctk.CTkFrame(
            dashboard_container, width=250, corner_radius=0, fg_color="#4756A6"
        )
        sidebar_dashboard.pack(side="left", fill="y")
        sidebar_dashboard.pack_propagate(False)

        # Sidebar Header
        sidebar_header = ctk.CTkFrame(sidebar_dashboard, fg_color="#a8a6d9", height=70)
        sidebar_header.pack(fill="x", padx=10, pady=10)
        sidebar_header.pack_propagate(False)

        # display_name = self.current_user.username if hasattr(self.current_user, 'username') else "User"
        # welcome_label_sidebar = ctk.CTkLabel(
        #     sidebar_header,
        #     text=f"Halo, {display_name}!",
        #     font=("Arial", 16, "bold"),
        #     text_color="white"
        # )
        # welcome_label_sidebar.pack(pady=20)

        # Menu Items
        menu_items = [
            ("Dashboard"  , "dashboard"),
            ("Kategori"   , "Kategori"),
            ("Users"      , "Users"),
            ("Barang"     , "Barang"),
            ("Peminjaman" , "Peminjaman"),
            ("Log History" , "History"),
        ]

        self.sidebar_buttons = {}

        for text, key in menu_items:
            print("DEBUG TEXT KEY = = = = ", text, key)
            btn = ctk.CTkButton(
                sidebar_dashboard,
                text=text,
                fg_color="transparent",
                hover_color="#394691",
                anchor="w",
                font=("Arial", 14),
                height=45,
                text_color="white",
                command=lambda k=key: self.show_dashboard_content(k)
            )
            btn.pack(fill="x", padx=10, pady=5)
            self.sidebar_buttons[key] = btn

        # Logout Button
        logout_frame = ctk.CTkFrame(sidebar_dashboard, fg_color="transparent")
        logout_frame.pack(side="bottom", fill="x", padx=10, pady=20)

        btn_logout_sidebar = ctk.CTkButton(
            logout_frame,
            text="Logout",
            fg_color="#E74C3C",
            hover_color="#C0392B",
            command=self.logout
        )
        btn_logout_sidebar.pack(fill="x")

        content_container = ctk.CTkFrame(
            dashboard_container,
            corner_radius=0,
            fg_color="#F5F6FA"
        )
        content_container.pack(side="right", fill="both", expand=True)

        self.content_area = content_container
        self.show_dashboard_content("dashboard")


    def show_dashboard_content(self, content_type):
        """Routing Konten Dashboard"""
        for widget in self.content_area.winfo_children():
            widget.destroy()
        
        # Highlight tombol aktif
        for key, btn in self.sidebar_buttons.items():
            btn.configure(fg_color="#2E3A7A" if key == content_type else "transparent")
        
        # Header Area
        # header_frame = ctk.CTkFrame(self.content_area, fg_color="white", height=80)
        # header_frame.pack(fill="x", padx=20, pady=20)
        # header_frame.pack_propagate(False)
        
        # titles = {
        #     "dashboard": "Dashboard Utama", "Kategori": "Kategori Barang",
        #     "Users": "Manajemen Pengguna", "Barang": "Manajemen Produk",
        #     "Peminjaman": "Data Peminjaman", "History" : "Log Barang"
        # }
        
        # ctk.CTkLabel(
        #     header_frame, text=titles.get(content_type, "Dashboard"), font=("Arial", 24, "bold")
        # ).pack(side="left", padx=30, pady=20)
        
        # Frame Konten Dinamis
        content_frame = ctk.CTkFrame(self.content_area, fg_color="transparent")
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)
        print("CONTENT TYE ", content_type)
        if content_type == "dashboard":
            self.show_dashboard_main(content_frame)
        elif content_type == "Kategori":
            self.show_kategori_content(content_frame)
        elif content_type == "Users":    
            self.show_users_content(content_frame)
        elif content_type == "Barang":    
            self.show_products_content(content_frame)
        elif content_type == "Peminjaman":    
            self.show_peminjaman_content(content_frame)
        elif content_type == "History":    
            self.show_log_content(content_frame)


    def show_dashboard_main(self, parent_frame):
        """Tampilan Dashboard Mirip Desain UI"""
        
        # --- Konfigurasi Warna (Sesuai Gambar) ---
        COLOR_BG_STATS_CONTAINER = "#9090E8"  
        COLOR_CARD_BG = "#2A2A72"       
        COLOR_TEXT_WHITE = "#FFFFFF"
        COLOR_HEADER_TABLE = "#E0E0E0"     
        COLOR_STATUS_GREEN = "#2ECC71"     
        COLOR_DIVIDER = "#CCCCCC"           

        dash_model = Dashboard(db)
        stats = dash_model.get_stats()
        recent_loans = dash_model.get_recent_loans()


        header_frame = ctk.CTkFrame(parent_frame, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 20))

        # Kiri: Home & Nama User
        left_header = ctk.CTkFrame(header_frame, fg_color="transparent")
        left_header.pack(side="left", pady=(10, 10))

        ctk.CTkLabel(
            left_header, text="Home", 
            font=("Arial", 28, "bold"), text_color="black"
        ).pack(anchor="w", pady=(0, 0))


        ctk.CTkLabel(
            header_frame, text="INVENTORY", 
            font=("Arial", 24, "bold"), text_color="black"
        ).pack(side="right", anchor="center")

        stats_container = ctk.CTkFrame(parent_frame, fg_color=COLOR_BG_STATS_CONTAINER, corner_radius=20)
        stats_container.pack(fill="x", pady=(0, 30), ipady=15) # ipady untuk padding vertikal dalam

        stats_config = [
            {"title": "Total Barang", "val": stats['products']},
            {"title": "Sedang Dipinjam", "val": stats['active_loans']},
            {"title": "Barang Rusak", "val": stats['damaged_items']},
            {"title": "Total User", "val": stats['users']} 
        ]

        # Grid 4 Kolom di dalam wadah ungu
        stats_container.columnconfigure((0, 1, 2, 3), weight=1)

        for i, item in enumerate(stats_config):
            # Kartu Biru Tua
            card = ctk.CTkFrame(stats_container, fg_color=COLOR_CARD_BG, corner_radius=15, width=150, height=120)
            card.grid(row=0, column=i, padx=10, pady=10)
            card.pack_propagate(False) # Agar ukuran frame tetap, tidak menyusut mengikuti teks

            # Angka Besar di Tengah
            ctk.CTkLabel(
                card, text=str(item['val']), 
                font=("Arial", 48, "bold"), text_color=COLOR_TEXT_WHITE
            ).place(relx=0.5, rely=0.4, anchor="center")

            # Judul Kecil di Bawah
            ctk.CTkLabel(
                card, text=item['title'], 
                font=("Arial", 12), text_color="#D1D1D1"
            ).place(relx=0.5, rely=0.8, anchor="center")

        # Container Tabel
        table_outer_frame = ctk.CTkFrame(parent_frame, fg_color="transparent")
        table_outer_frame.pack(fill="both", expand=True)

        # Header Tabel (Background Abu-abu)
        headers = ["ID", "Peminjam", "Tanggal Pinjam", "Status", "Keterangan"]
        header_frame = ctk.CTkFrame(table_outer_frame, fg_color=COLOR_HEADER_TABLE, height=45, corner_radius=5)
        header_frame.pack(fill="x", pady=(0, 5))

        # Konfigurasi Grid Column Weights
        # Kita tambah kolom kecil (0.1) di antara data untuk garis pemisah visual
        column_weights = [1, 1, 3, 1, 3, 1, 2, 1, 3] 
        
        # Fungsi helper untuk separator vertikal
        def create_separator(parent, col_idx):
            sep = ctk.CTkFrame(parent, fg_color=COLOR_DIVIDER, width=2, height=20)
            sep.grid(row=0, column=col_idx, pady=5, sticky="ns")

        # Render Header Text
        col_idx = 0
        for h in headers:
            header_frame.columnconfigure(col_idx, weight=column_weights[col_idx])
            ctk.CTkLabel(
                header_frame, text=h, 
                font=("Arial", 13, "bold"), text_color="black"
            ).grid(row=0, column=col_idx, pady=10, sticky="ew")
            
            # Tambah separator (kecuali setelah kolom terakhir)
            if h != headers[-1]:
                col_idx += 1
                header_frame.columnconfigure(col_idx, weight=0) # Separator tidak butuh weight besar
                # Di header biasanya tidak ada garis vertikal tegas, tapi opsional jika mau ditambah
                col_idx += 1
            else:
                col_idx += 1

        # Scrollable Content
        scroll_frame = ctk.CTkScrollableFrame(table_outer_frame, fg_color="white", corner_radius=0, height=300)
        scroll_frame.pack(fill="both", expand=True)

        if not recent_loans:
            ctk.CTkLabel(scroll_frame, text="Belum ada data", text_color="gray").pack(pady=20)
        else:
            for idx, loan in enumerate(recent_loans):
                row_frame = ctk.CTkFrame(scroll_frame, fg_color="white")
                row_frame.pack(fill="x", pady=2)
                
                # Setup grid yang sama persis dengan header
                c_idx = 0
                for w in column_weights:
                    row_frame.columnconfigure(c_idx, weight=w)
                    c_idx += 1

                l_id = loan['id']
                l_name = loan['nama_peminjam']
                l_date = loan['tanggal_pinjam'] 
                l_status = loan['status']
                l_ket = loan['keterangan'] if loan['keterangan'] else "-"

                # Mapping Warna Status
                status_bg = COLOR_STATUS_GREEN
                if "DIPINJAM" in l_status.upper(): status_bg = "#E67E22" # Orange
                elif "RUSAK" in l_status.upper(): status_bg = "#C0392B" # Merah

                # 1. ID
                ctk.CTkLabel(row_frame, text=str(l_id), text_color="black", font=("Arial", 13, "bold")).grid(row=0, column=0, pady=10)
                create_separator(row_frame, 1)

                # 2. Peminjam
                ctk.CTkLabel(row_frame, text=l_name, text_color="black").grid(row=0, column=2, pady=10)
                create_separator(row_frame, 3)

                # 3. Tanggal
                ctk.CTkLabel(row_frame, text=l_date, text_color="black").grid(row=0, column=4, pady=10)
                create_separator(row_frame, 5)

                # 4. Status (Bentuk Pill / Rounded)
                status_btn = ctk.CTkButton(
                    row_frame, text=l_status, 
                    fg_color=status_bg, 
                    hover=False,
                    height=25, 
                    width=80,
                    corner_radius=20, # Membuatnya bulat lonjong
                    font=("Arial", 11, "bold")
                )
                status_btn.grid(row=0, column=6, pady=5)
                create_separator(row_frame, 7)

                # 5. Keterangan
                ctk.CTkLabel(row_frame, text=l_ket, text_color="gray").grid(row=0, column=8, pady=10)

    # --- PLACEHOLDER FUNCTIONS ---
    # ---------------------------------------------------------
    # BAGIAN MANAJEMEN KATEGORI
    # ---------------------------------------------------------

    def show_kategori_content(self, parent_frame):
        """Halaman Utama CRUD Kategori"""
        
        top_frame = ctk.CTkFrame(parent_frame, fg_color="transparent")
        top_frame.pack(fill="x", pady=(0, 20))

        ctk.CTkLabel(
            top_frame, 
            text="Daftar Kategori Barang", 
            font=("Arial", 20, "bold"),
            text_color="#2C3E50"
        ).pack(side="left")

        btn_add = ctk.CTkButton(
            top_frame,
            text="+ Tambah Kategori",
            fg_color="#27AE60",
            hover_color="#2ECC71",
            command=lambda: self.open_kategori_form()
        )
        btn_add.pack(side="right")

        header_frame = ctk.CTkFrame(parent_frame, fg_color="#34495E", height=40)
        header_frame.pack(fill="x")
        
        headers = ["ID", "Nama Kategori", "Kode Prefix", "Deskripsi", "Aksi"]
        weights = [1, 3, 2, 4, 2] # Lebar kolom relatif

        for i, h in enumerate(headers):
            header_frame.columnconfigure(i, weight=weights[i])
            ctk.CTkLabel(header_frame, text=h, text_color="white", font=("Arial", 12, "bold")).grid(row=0, column=i, pady=10, sticky="ew")

        self.scroll_kategori = ctk.CTkScrollableFrame(parent_frame, fg_color="transparent")
        self.scroll_kategori.pack(fill="both", expand=True, pady=5)
        
        self.refresh_kategori_table()

    def refresh_kategori_table(self):
        """Mengambil data dari DB dan merender ulang tabel"""
        # Bersihkan tabel lama
        for widget in self.scroll_kategori.winfo_children():
            widget.destroy()

        data_kategori = Kategori.get_all(db)

        if not data_kategori:
            ctk.CTkLabel(self.scroll_kategori, text="Belum ada data kategori.", text_color="gray").pack(pady=20)
            return

        weights = [1, 3, 2, 4, 2]
        counter = 0

        for idx, item in enumerate(data_kategori):
            # Warna zebra striping
            bg_color = "white" if idx % 2 == 0 else "#ECF0F1"
            
            row = ctk.CTkFrame(self.scroll_kategori, fg_color=bg_color, corner_radius=5)
            row.pack(fill="x", pady=2)

            counter += 1
            # Render Kolom Data
            values = [counter, item['nama_kategori'], item['kode_prefix'], item['deskripsi']]
            
            for i, val in enumerate(values):
                row.columnconfigure(i, weight=weights[i])
                ctk.CTkLabel(row, text=str(val), text_color="#2C3E50").grid(row=0, column=i, pady=10)

            # Render Kolom Aksi (Tombol Edit & Hapus)
            row.columnconfigure(4, weight=weights[4])
            action_frame = ctk.CTkFrame(row, fg_color="transparent")
            action_frame.grid(row=0, column=4)

            btn_edit = ctk.CTkButton(action_frame, text="Edit", width=50, fg_color="#F39C12", 
                                     font=("Arial", 11), height=24,
                                     command=lambda x=item: self.open_kategori_form(x))
            btn_edit.pack(side="left", padx=2)

            btn_del = ctk.CTkButton(action_frame, text="Hapus", width=50, fg_color="#C0392B", 
                                    font=("Arial", 11), height=24,
                                    command=lambda x=item: self.delete_kategori(x))
            btn_del.pack(side="left", padx=2)

    def open_kategori_form(self, data=None):
        """Membuka jendela popup untuk Tambah/Edit"""
        window = ctk.CTkToplevel(self)
        window.title("Form Kategori")
        window.geometry("400x450")

        title_text = "Edit Kategori" if data else "Tambah Kategori Baru"
        ctk.CTkLabel(window, text=title_text, font=("Arial", 18, "bold")).pack(pady=20)

        ctk.CTkLabel(window, text="Nama Kategori:").pack(anchor="w", padx=20)
        entry_nama = ctk.CTkEntry(window, width=360)
        entry_nama.pack(padx=20, pady=(0, 10))

        ctk.CTkLabel(window, text="Kode Prefix (Cth: ELK, MEB):").pack(anchor="w", padx=20)
        entry_kode = ctk.CTkEntry(window, width=360)
        entry_kode.pack(padx=20, pady=(0, 10))

        ctk.CTkLabel(window, text="Deskripsi:").pack(anchor="w", padx=20)
        entry_desc = ctk.CTkTextbox(window, width=360, height=100)
        entry_desc.pack(padx=20, pady=(0, 20))

        # Jika Edit, isi form dengan data lama
        if data:
            entry_nama.insert(0, data['nama_kategori'])
            entry_kode.insert(0, data['kode_prefix'])
            entry_desc.insert("1.0", data['deskripsi'])

        def save_data():
            nama = entry_nama.get()
            kode = entry_kode.get()
            desc = entry_desc.get("1.0", "end-1c")

            if not nama or not kode:
                messagebox.showwarning("Peringatan", "Nama dan Kode Prefix harus diisi!")
                return

            try:
                if data:
                    # Mode UPDATE
                    kat = Kategori(nama, kode, desc, id=data['id'])
                    kat.update(db)
                    messagebox.showinfo("Sukses", "Data berhasil diperbarui!")
                else:
                    # Mode CREATE
                    kat = Kategori(nama, kode, desc)
                    kat.create(db)
                    messagebox.showinfo("Sukses", "Data berhasil ditambahkan!")
                
                window.destroy()
                self.refresh_kategori_table()

            except Exception as e:
                messagebox.showerror("Error", f"Gagal menyimpan: {e}")

        ctk.CTkButton(window, text="SIMPAN DATA", fg_color="#27AE60", width=360, command=save_data).pack(pady=10)

    def delete_kategori(self, data):
        confirm = messagebox.askyesno("Konfirmasi", f"Yakin ingin menghapus kategori '{data['nama_kategori']}'?")
        if confirm:
            try:
                kat = Kategori(data['nama_kategori'], data['kode_prefix'], id=data['id'])
                kat.delete(db)
                self.refresh_kategori_table()
                messagebox.showinfo("Info", "Data berhasil dihapus")
            except Exception as e:
                messagebox.showerror("Error", f"Gagal menghapus: {e}")

    def show_users_content(self, parent_frame):
        top_frame = ctk.CTkFrame(parent_frame, fg_color="transparent")
        top_frame.pack(fill="x", pady=(0, 20))

        ctk.CTkLabel(
            top_frame, 
            text="Daftar User", 
            font=("Arial", 20, "bold"),
            text_color="#2C3E50"
        ).pack(side="left")

        btn_add = ctk.CTkButton(
            top_frame,
            text="+ Tambah User",
            fg_color="#27AE60",
            hover_color="#2ECC71",
            command=lambda: self.open_user_form()
        )
        btn_add.pack(side="right")

        header_frame = ctk.CTkFrame(parent_frame, fg_color="#34495E", height=40)
        header_frame.pack(fill="x")
        
        headers = ["ID", "Username", "Fullname", "Email", "Aksi"]
        weights = [1, 2, 3, 3, 2]

        for i, h in enumerate(headers):
            header_frame.columnconfigure(i, weight=weights[i])
            ctk.CTkLabel(header_frame, text=h, text_color="white", font=("Arial", 12, "bold")).grid(row=0, column=i, pady=10, sticky="ew")

        self.scroll_user = ctk.CTkScrollableFrame(parent_frame, fg_color="transparent")
        self.scroll_user.pack(fill="both", expand=True, pady=5)
        
        self.refresh_user_table()

    def refresh_user_table(self):
        for widget in self.scroll_user.winfo_children():
            widget.destroy()

        data_user = User.get_all(db)

        if not data_user:
            ctk.CTkLabel(self.scroll_user, text="Belum ada user.", text_color="gray").pack(pady=20)
            return

        weights = [1, 2, 3, 3, 2]
        counter = 0;
        for idx, item in enumerate(data_user):
            bg_color = "white" if idx % 2 == 0 else "#ECF0F1"
            
            row = ctk.CTkFrame(self.scroll_user, fg_color=bg_color, corner_radius=5)
            row.pack(fill="x", pady=2)

            counter += 1
            values = [
                counter,
                item['username'], 
                item['fullname'], 
                item['email']
            ]
            
            for i, val in enumerate(values):
                row.columnconfigure(i, weight=weights[i])
                ctk.CTkLabel(row, text=str(val), text_color="#2C3E50").grid(row=0, column=i, pady=10)

            row.columnconfigure(4, weight=weights[4])
            action_frame = ctk.CTkFrame(row, fg_color="transparent")
            action_frame.grid(row=0, column=4)

            btn_edit = ctk.CTkButton(
                action_frame, text="Edit", width=50,
                fg_color="#F39C12",
                font=("Arial", 11), height=24,
                command=lambda x=item: self.open_user_form(x)
            )
            btn_edit.pack(side="left", padx=2)

            btn_del = ctk.CTkButton(
                action_frame, text="Hapus", width=50,
                fg_color="#C0392B",
                font=("Arial", 11), height=24,
                command=lambda x=item: self.delete_user(x)
            )
            btn_del.pack(side="left", padx=2)

    def open_user_form(self, data=None):
        window = ctk.CTkToplevel(self)
        window.title("Form User")
        window.geometry("400x450")

        title_text = "Edit User" if data else "Tambah User Baru"
        ctk.CTkLabel(window, text=title_text, font=("Arial", 18, "bold")).pack(pady=20)

        ctk.CTkLabel(window, text="Username:").pack(anchor="w", padx=20)
        entry_username = ctk.CTkEntry(window, width=360)
        entry_username.pack(padx=20, pady=(0, 10))

        ctk.CTkLabel(window, text="Password:").pack(anchor="w", padx=20)
        entry_password = ctk.CTkEntry(window, width=360, show="*")
        entry_password.pack(padx=20, pady=(0, 10))

        ctk.CTkLabel(window, text="Fullname:").pack(anchor="w", padx=20)
        entry_fullname = ctk.CTkEntry(window, width=360)
        entry_fullname.pack(padx=20, pady=(0, 10))

        ctk.CTkLabel(window, text="Email:").pack(anchor="w", padx=20)
        entry_email = ctk.CTkEntry(window, width=360)
        entry_email.pack(padx=20, pady=(0, 20))

        if data:
            entry_username.insert(0, data['username'])
            entry_fullname.insert(0, data['fullname'])
            entry_email.insert(0, data['email'])

        def save_data():
            username = entry_username.get()
            password = entry_password.get()
            fullname = entry_fullname.get()
            email = entry_email.get()

            if not username or not email:
                messagebox.showwarning("Peringatan", "Username dan Email wajib diisi!")
                return

            try:
                if data:
                    user = User(username, password, fullname, email, id=data['id'])
                    status, msg = user.update(db)
                else:
                    user = User(username, password, fullname, email)
                    status, msg = user.create(db)

                if status:
                    messagebox.showinfo("Sukses", msg)
                    window.destroy()
                    self.refresh_user_table()
                else:
                    messagebox.showerror("Error", msg)

            except Exception as e:
                messagebox.showerror("Error", f"Gagal menyimpan: {e}")

        ctk.CTkButton(window, text="SIMPAN USER", fg_color="#27AE60", width=360, command=save_data).pack(pady=10)

    def delete_user(self, data):
        confirm = messagebox.askyesno("Konfirmasi", f"Yakin ingin menghapus user '{data['username']}'?")
        if confirm:
            try:
                user = User(data['username'], None, data['fullname'], data['email'], id=data['id'])
                user.delete(db)
                self.refresh_user_table()
                messagebox.showinfo("Info", "User berhasil dihapus")
            except Exception as e:
                messagebox.showerror("Error", f"Gagal menghapus: {e}")


    def show_products_content(self, parent_frame):
        # --- Bagian Judul dan Tombol Tambah ---
        top_frame = ctk.CTkFrame(parent_frame, fg_color="transparent")
        top_frame.pack(fill="x", pady=(0, 20))

        ctk.CTkLabel(
            top_frame, 
            text="Daftar Barang", 
            font=("Arial", 24, "bold"),
            text_color="#2C3E50"
        ).pack(side="left")

        btn_add = ctk.CTkButton(
            top_frame,
            text="+ Tambah Barang",
            fg_color="#27AE60",
            hover_color="#2ECC71",
            font=("Arial", 13, "bold"),
            height=35,
            command=lambda: self.open_barang_form()
        )
        btn_add.pack(side="right")

        # --- Area Scroll untuk Kartu ---
        # Tidak perlu header frame lagi
        self.scroll_barang = ctk.CTkScrollableFrame(parent_frame, fg_color="transparent")
        self.scroll_barang.pack(fill="both", expand=True, pady=5)
        
        # Konfigurasi kolom agar kartu lebar merata (responsif)
        # Kita set agar ada 3 kolom (0, 1, 2)
        self.scroll_barang.columnconfigure(0, weight=1)
        self.scroll_barang.columnconfigure(1, weight=1)
        self.scroll_barang.columnconfigure(2, weight=1)

        self.refresh_barang_table()

    def refresh_barang_table(self):
        # Hapus semua widget lama
        for widget in self.scroll_barang.winfo_children():
            widget.destroy()

        data_barang = Barang.get_all(db)

        if not data_barang:
            ctk.CTkLabel(
                self.scroll_barang, 
                text="Belum ada data barang.", 
                text_color="gray",
                font=("Arial", 14)
            ).pack(pady=40)
            return

        # Konfigurasi Grid
        columns_per_row = 3  # Jumlah kartu per baris

        for idx, item in enumerate(data_barang):
            # Hitung posisi baris dan kolom
            row_pos = idx // columns_per_row
            col_pos = idx % columns_per_row

            # --- Membuat Kartu (Card) ---
            card = ctk.CTkFrame(
                self.scroll_barang, 
                fg_color="white",       # Warna latar kartu putih agar bersih
                corner_radius=10,       # Sudut membulat
                border_width=1,         # Border tipis
                border_color="#BDC3C7"  # Warna border abu-abu
            )
            # Grid dengan padding agar ada jarak antar kartu
            card.grid(row=row_pos, column=col_pos, sticky="nsew", padx=10, pady=10)

            # Kode Barang (Kecil di atas)
            kode_full = f"{item['kode_prefix']}-{item['kode_barang']}"
            ctk.CTkLabel(
                card, 
                text=f"{item['nama_kategori']} • {kode_full}", 
                font=("Arial", 11),
                text_color="#7F8C8D"
            ).pack(fill="x", padx=15, pady=(15, 0), anchor="w")

            # Nama Barang (Besar & Bold)
            ctk.CTkLabel(
                card, 
                text=item['nama_barang'], 
                font=("Arial", 16, "bold"),
                text_color="#2C3E50",
                wraplength=200,  # Agar teks turun ke bawah jika kepanjangan
                justify="left"
            ).pack(fill="x", padx=15, pady=(0, 10), anchor="w")

            # --- Info Status & Kondisi (Badge Style) ---
            info_frame = ctk.CTkFrame(card, fg_color="transparent")
            info_frame.pack(fill="x", padx=15, pady=(0, 15))

            # Warna teks status biar lebih informatif
            status_color = "#27AE60" if item['status'] == "TERSEDIA" else "#C0392B" 
            
            # Label Kondisi
            ctk.CTkLabel(info_frame, text=f"Kondisi: {item['kondisi']}", font=("Arial", 12), text_color="#34495E").pack(side="left")
            
            # Label Status (Kanan)
            ctk.CTkLabel(
                info_frame, 
                text=item['status'], 
                font=("Arial", 12, "bold"), 
                text_color=status_color
            ).pack(side="right")

            # --- Tombol Aksi (Full Width di Bawah) ---
            action_frame = ctk.CTkFrame(card, fg_color="transparent", height=40)
            action_frame.pack(fill="x", padx=10, pady=(0, 10))
            
            # Grid 2 kolom untuk tombol agar besarnya sama (50:50)
            action_frame.columnconfigure(0, weight=1)
            action_frame.columnconfigure(1, weight=1)

            btn_edit = ctk.CTkButton(
                action_frame, 
                text="Edit", 
                fg_color="#F39C12", 
                hover_color="#D68910",
                font=("Arial", 12, "bold"),
                height=30,
                command=lambda x=item: self.open_barang_form(x)
            )
            btn_edit.grid(row=0, column=0, padx=(0, 5), sticky="ew")

            btn_del = ctk.CTkButton(
                action_frame, 
                text="Hapus", 
                fg_color="#E74C3C", 
                hover_color="#C0392B",
                font=("Arial", 12, "bold"),
                height=30,
                command=lambda x=item: self.delete_barang(x)
            )
            btn_del.grid(row=0, column=1, padx=(5, 0), sticky="ew")

    def open_barang_form(self, data=None):
        window = ctk.CTkToplevel(self)
        window.title("Form Barang")
        window.geometry("430x620")

        ctk.CTkLabel(window, text="Edit Barang" if data else "Tambah Barang", font=("Arial", 18, "bold")).pack(pady=20)

        # Dropdown Kategori
        ctk.CTkLabel(window, text="Kategori:").pack(anchor="w", padx=20)
        kategori_data = Kategori.get_all(db)
        kategori_dict = {k['nama_kategori']: k['id'] for k in kategori_data}

        cb_kategori = ctk.CTkComboBox(window, width=380, values=list(kategori_dict.keys()))
        cb_kategori.pack(padx=20, pady=(0,10))

        ctk.CTkLabel(window, text="Kode Barang:").pack(anchor="w", padx=20)
        entry_kode = ctk.CTkEntry(window, width=380)
        entry_kode.pack(padx=20, pady=(0,10))

        ctk.CTkLabel(window, text="Nama Barang:").pack(anchor="w", padx=20)
        entry_nama = ctk.CTkEntry(window, width=380)
        entry_nama.pack(padx=20, pady=(0,10))

        ctk.CTkLabel(window, text="Deskripsi:").pack(anchor="w", padx=20)
        entry_desc = ctk.CTkTextbox(window, width=380, height=80)
        entry_desc.pack(padx=20, pady=(0,10))

        ctk.CTkLabel(window, text="Kondisi:").pack(anchor="w", padx=20)
        entry_kondisi = ctk.CTkEntry(window, width=380)
        entry_kondisi.pack(padx=20, pady=(0,10))

        ctk.CTkLabel(window, text="Status:").pack(anchor="w", padx=20)
        entry_status = ctk.CTkComboBox(window, width=380, values=list(['TERSEDIA', 'DIPINJAM', 'RUSAK', 'HILANG', 'NONAKTIF']))
        entry_status.pack(padx=20, pady=(0,20))
        if data:
            cb_kategori.set(data['nama_kategori'])
            
            entry_kode.insert(0, data['kode_barang'])
            entry_nama.insert(0, data['nama_barang'])
            
            entry_desc.delete("1.0", "end")
            entry_desc.insert("1.0", data['deskripsi'])
            
            entry_kondisi.insert(0, data['kondisi'])
            
            entry_status.set(data['status'])

        def save_data():
            kategori_id = kategori_dict.get(cb_kategori.get())
            kode_barang = entry_kode.get()
            nama_barang = entry_nama.get()
            deskripsi = entry_desc.get("1.0", "end-1c")
            kondisi = entry_kondisi.get()
            status = entry_status.get()

            if not kategori_id or not kode_barang or not nama_barang:
                messagebox.showwarning("Peringatan", "Kategori, Kode Barang, dan Nama Barang wajib diisi!")
                return

            try:
                if data:
                    barang = Barang(
                        kategori_id=kategori_id, kode_barang=kode_barang,
                        nama_barang=nama_barang, deskripsi=deskripsi,
                        kondisi=kondisi, status=status, id=data['id']
                    )
                    ok, msg = barang.update(db)
                else:
                    barang = Barang(
                        kategori_id=kategori_id, kode_barang=kode_barang,
                        nama_barang=nama_barang, deskripsi=deskripsi,
                        kondisi=kondisi, status=status
                    )
                    ok, msg = barang.create(db)

                if ok:
                    messagebox.showinfo("Sukses", msg)
                    window.destroy()
                    self.refresh_barang_table()
                else:
                    messagebox.showerror("Error", msg)

            except Exception as e:
                messagebox.showerror("Error", f"Gagal menyimpan: {e}")

        ctk.CTkButton(window, text="SIMPAN BARANG", fg_color="#27AE60", width=380, command=save_data).pack(pady=10)

    def delete_barang(self, data):
        confirm = messagebox.askyesno("Konfirmasi", f"Yakin ingin menghapus barang '{data['nama_barang']}'?")
        if confirm:
            try:
                barang = Barang(id=data['id'])
                barang.delete(db)
                self.refresh_barang_table()
                messagebox.showinfo("Info", "Barang berhasil dihapus")
            except Exception as e:
                messagebox.showerror("Error", f"Gagal menghapus: {e}")

    def show_peminjaman_content(self, parent_frame):
        top_frame = ctk.CTkFrame(parent_frame, fg_color="transparent")
        top_frame.pack(fill="x", pady=(0, 20))

        ctk.CTkLabel(
            top_frame, 
            text="Daftar Peminjaman", 
            font=("Arial", 20, "bold"),
            text_color="#2C3E50"
        ).pack(side="left")

        btn_add = ctk.CTkButton(
            top_frame,
            text="+ Tambah Peminjaman",
            fg_color="#27AE60",
            hover_color="#2ECC71",
            command=lambda: self.open_peminjaman_form()
        )
        btn_add.pack(side="right")

        self.scroll_peminjaman = ctk.CTkScrollableFrame(parent_frame, fg_color="transparent")
        self.scroll_peminjaman.pack(fill="both", expand=True, pady=5)
        
        self.refresh_peminjaman_table()

    def refresh_peminjaman_table(self):
        for widget in self.scroll_peminjaman.winfo_children():
            widget.destroy()

        data_peminjaman = Peminjaman.get_all(db)

        if not data_peminjaman:
            ctk.CTkLabel(
                self.scroll_peminjaman, 
                text="Belum ada data peminjaman.", 
                text_color="gray"
            ).pack(pady=20)
            return

        status_colors = {
            'DIPROSES': '#3498DB',
            'DIPINJAM': '#F39C12',
            'TERLAMBAT': '#E74C3C',
            'SELESAI': '#27AE60',
            'DIBATALKAN': '#95A5A6'
        }
        
        for item in data_peminjaman:
            card = ctk.CTkFrame(self.scroll_peminjaman, fg_color="white", corner_radius=10)
            card.pack(fill="x", pady=8, padx=5)

            # --- Header: Nama & Status ---
            header_frame = ctk.CTkFrame(card, fg_color="transparent")
            header_frame.pack(fill="x", padx=15, pady=(15, 5))

            ctk.CTkLabel(
                header_frame, 
                text=item['nama_peminjam'], 
                font=("Arial", 16, "bold"),
                text_color="#2C3E50"
            ).pack(side="left")

            status_val = item['status']
            ctk.CTkLabel(
                header_frame, 
                text=status_val, 
                text_color="white",
                fg_color=status_colors.get(status_val, '#95A5A6'),
                corner_radius=6,
                width=80,
                height=24,
                font=("Arial", 11, "bold")
            ).pack(side="right")

            # --- Body: Info Grid ---
            info_frame = ctk.CTkFrame(card, fg_color="#F7F9F9", corner_radius=6)
            info_frame.pack(fill="x", padx=15, pady=10)

            tgl_pinjam = item['tanggal_pinjam'].strftime("%d/%m/%Y") if item['tanggal_pinjam'] else "-"
            tgl_kembali = item['tanggal_kembali'].strftime("%d/%m/%Y") if item['tanggal_kembali'] else "-"
            progress_barang = f"{item['belum_kembali']} / {item['jumlah_barang']} Unit"

            infos = [
                ("Tgl Pinjam", tgl_pinjam),
                ("Tgl Kembali", tgl_kembali),
                ("Barang Dipinjam", progress_barang)
            ]

            for i, (label, val) in enumerate(infos):
                info_frame.columnconfigure(i, weight=1)
                box = ctk.CTkFrame(info_frame, fg_color="transparent")
                box.grid(row=0, column=i, pady=8, padx=10, sticky="ew")
                ctk.CTkLabel(box, text=label, font=("Arial", 10), text_color="gray").pack()
                ctk.CTkLabel(box, text=val, font=("Arial", 12, "bold"), text_color="#34495E").pack()

            # --- Footer: Tombol Aksi ---
            action_frame = ctk.CTkFrame(card, fg_color="transparent")
            action_frame.pack(fill="x", padx=15, pady=(0, 15))

            # 1. Tombol Detail (Selalu ada)
            ctk.CTkButton(
                action_frame, text="Detail", width=80, height=28,
                fg_color="#34495E", hover_color="#2C3E50", font=("Arial", 11),
                command=lambda x=item: self.show_peminjaman_detail(x)
            ).pack(side="right", padx=(5, 0))

            # 2. Tombol Aksi Cepat (Next Action berdasarkan Status)
            next_actions = Peminjaman.get_next_action(status_val)
            for action_code, action_label, action_color in next_actions:
                ctk.CTkButton(
                    action_frame, text=action_label, width=80, height=28,
                    fg_color=action_color, font=("Arial", 11),
                    command=lambda x=item, ac=action_code: self.handle_status_change(x, ac)
                ).pack(side="right", padx=(5, 0))

            # 3. Tombol Edit (Hanya jika belum final)
            if Peminjaman.is_editable(status_val):
                ctk.CTkButton(
                    action_frame, text="Edit", width=80, height=28,
                    fg_color="#F39C12", hover_color="#E67E22", font=("Arial", 11),
                    command=lambda x=item: self.open_peminjaman_form(x)
                ).pack(side="right", padx=(5, 0))

            # 4. Tombol Batalkan (Jika belum final)
            if status_val not in Peminjaman.FINAL_STATUS:
                ctk.CTkButton(
                    action_frame, text="Batal", width=80, height=28,
                    fg_color="#C0392B", hover_color="#922B21", font=("Arial", 11),
                    command=lambda x=item: self.cancel_peminjaman(x)
                ).pack(side="left")
            else:
                # Jika sudah final, tampilkan tombol hapus history
                ctk.CTkButton(
                    action_frame, text="Hapus", width=80, height=28,
                    fg_color="#7F8C8D", hover_color="#95A5A6", font=("Arial", 11),
                    command=lambda x=item: self.delete_peminjaman(x)
                ).pack(side="left")

    def handle_status_change(self, item, action_code):
        """Menangani perubahan status dari tombol cepat di kartu"""
        success = False
        msg = ""

        confirm_msg = f"Anda yakin ingin mengubah status menjadi {action_code}?"
        if not messagebox.askyesno("Konfirmasi", confirm_msg):
            return

        if action_code == 'DIPINJAM':
            success, msg = Peminjaman.proses_to_dipinjam(db, item['id'])
        elif action_code == 'SELESAI':
            success, msg = Peminjaman.dipinjam_to_selesai(db, item['id'])
        elif action_code == 'TERLAMBAT':
            success, msg = Peminjaman.dipinjam_to_terlambat(db, item['id'])
        
        if success:
            messagebox.showinfo("Sukses", msg)
            self.refresh_peminjaman_table()
        else:
            messagebox.showerror("Gagal", msg)

    def cancel_peminjaman(self, item):
        """Wrapper untuk membatalkan peminjaman"""
        if messagebox.askyesno("Batalkan", f"Batalkan peminjaman {item['nama_peminjam']}?"):
            success, msg = Peminjaman.batalkan(db, item['id'])
            if success:
                messagebox.showinfo("Sukses", msg)
                self.refresh_peminjaman_table()
            else:
                messagebox.showerror("Gagal", msg)

    def open_peminjaman_form(self, data=None):
        """Form tambah/edit - Status input dihapus karena dihandle logic"""
        window = ctk.CTkToplevel(self)
        window.title("Form Peminjaman")
        window.geometry("500x450")
        window.grab_set()

        ctk.CTkLabel(
            window, 
            text="Edit Peminjaman" if data else "Tambah Peminjaman", 
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        ctk.CTkLabel(window, text="Nama Peminjam: *").pack(anchor="w", padx=20)
        entry_nama = ctk.CTkEntry(window, width=450)
        entry_nama.pack(padx=20, pady=(0, 10))

        ctk.CTkLabel(window, text="Tanggal Pinjam: * (YYYY-MM-DD)").pack(anchor="w", padx=20)
        entry_tgl_pinjam = ctk.CTkEntry(window, width=450)
        entry_tgl_pinjam.pack(padx=20, pady=(0, 10))

        ctk.CTkLabel(window, text="Tanggal Kembali: (YYYY-MM-DD)").pack(anchor="w", padx=20)
        entry_tgl_kembali = ctk.CTkEntry(window, width=450)
        entry_tgl_kembali.pack(padx=20, pady=(0, 10))

        ctk.CTkLabel(window, text="Keterangan:").pack(anchor="w", padx=20)
        entry_keterangan = ctk.CTkTextbox(window, width=450, height=100)
        entry_keterangan.pack(padx=20, pady=(0, 20))

        # Isi data jika edit
        if data:
            entry_nama.insert(0, data['nama_peminjam'])
            if data['tanggal_pinjam']:
                val_pinjam = data['tanggal_pinjam']
                if isinstance(val_pinjam, str): # Handle jika string
                    val_pinjam = datetime.strptime(val_pinjam, "%Y-%m-%d").date()
                entry_tgl_pinjam.insert(0, val_pinjam.strftime("%Y-%m-%d"))
                
            if data['tanggal_kembali']:
                val_kembali = data['tanggal_kembali']
                if isinstance(val_kembali, str):
                    val_kembali = datetime.strptime(val_kembali, "%Y-%m-%d").date()
                entry_tgl_kembali.insert(0, val_kembali.strftime("%Y-%m-%d"))

            if data['keterangan']:
                entry_keterangan.insert("1.0", data['keterangan'])

        def save_data():
            nama = entry_nama.get().strip()
            tgl_pinjam_str = entry_tgl_pinjam.get().strip()
            tgl_kembali_str = entry_tgl_kembali.get().strip()
            keterangan = entry_keterangan.get("1.0", "end-1c").strip()

            if not tgl_pinjam_str:
                messagebox.showwarning("Warning", "Tanggal pinjam wajib diisi")
                return

            try:
                # Konversi string tanggal
                tgl_pinjam = datetime.strptime(tgl_pinjam_str, "%Y-%m-%d").date()
                tgl_kembali = None
                if tgl_kembali_str:
                    tgl_kembali = datetime.strptime(tgl_kembali_str, "%Y-%m-%d").date()

                if data:
                    # Update (Status tidak berubah)
                    peminjaman = Peminjaman(
                        id=data['id'],
                        nama_peminjam=nama,
                        tanggal_pinjam=tgl_pinjam,
                        tanggal_kembali=tgl_kembali,
                        keterangan=keterangan
                    )
                    ok, msg = peminjaman.update(db)
                else:
                    # Create (Status otomatis DIPROSES)
                    peminjaman = Peminjaman(
                        nama_peminjam=nama,
                        tanggal_pinjam=tgl_pinjam,
                        tanggal_kembali=tgl_kembali,
                        keterangan=keterangan
                    )
                    ok, msg = peminjaman.create(db)

                if ok:
                    messagebox.showinfo("Sukses", msg)
                    window.destroy()
                    self.refresh_peminjaman_table()
                    # Jika data baru, buka detail untuk tambah barang
                    if not data and peminjaman.id:
                        self.show_peminjaman_detail({'id': peminjaman.id, 'nama_peminjam': nama})
                else:
                    messagebox.showerror("Error", msg)

            except ValueError:
                messagebox.showwarning("Error", "Format tanggal salah! Gunakan YYYY-MM-DD")
            except Exception as e:
                messagebox.showerror("Error", f"Terjadi kesalahan: {e}")

        ctk.CTkButton(
            window, 
            text="SIMPAN", 
            fg_color="#27AE60", 
            width=450, 
            command=save_data
        ).pack(pady=10)

    def delete_peminjaman(self, data):
        """Hapus permanen peminjaman (biasanya untuk history lama)"""
        confirm = messagebox.askyesno(
            "Hapus Permanen", 
            f"Hapus data peminjaman '{data['nama_peminjam']}' secara permanen?"
        )
        if confirm:
            peminjaman = Peminjaman(id=data['id'])
            ok, msg = peminjaman.delete(db)
            if ok:
                self.refresh_peminjaman_table()
                messagebox.showinfo("Info", msg)
            else:
                messagebox.showerror("Error", msg)

    def show_peminjaman_detail(self, data):
        """Tampilkan detail peminjaman (barang yang dipinjam)"""
        window = ctk.CTkToplevel(self)
        window.title(f"Detail Peminjaman - {data['nama_peminjam']}")
        window.geometry("800x600")
        window.grab_set()

        self.current_peminjaman_id = data['id']
        self.detail_window = window

        # Header
        header_frame = ctk.CTkFrame(window, fg_color="transparent")
        header_frame.pack(fill="x", padx=20, pady=20)

        ctk.CTkLabel(
            header_frame, 
            text=f"Detail Peminjaman: {data['nama_peminjam']}", 
            font=("Arial", 18, "bold"),
            text_color="#2C3E50"
        ).pack(side="left")

        btn_add_barang = ctk.CTkButton(
            header_frame,
            text="+ Tambah Barang",
            fg_color="#27AE60",
            hover_color="#2ECC71",
            command=lambda: self.open_detail_form()
        )
        btn_add_barang.pack(side="right")

        # Tabel header
        table_header = ctk.CTkFrame(window, fg_color="#34495E", height=40)
        table_header.pack(fill="x", padx=20)
        
        headers = ["No", "Kode Barang", "Nama Barang", "Kondisi Pinjam", "Status", "Aksi"]
        weights = [1, 2, 3, 2, 2, 2]

        for i, h in enumerate(headers):
            table_header.columnconfigure(i, weight=weights[i])
            ctk.CTkLabel(
                table_header, 
                text=h, 
                text_color="white", 
                font=("Arial", 12, "bold")
            ).grid(row=0, column=i, pady=10, sticky="ew")

        # Scrollable frame untuk detail
        self.scroll_detail = ctk.CTkScrollableFrame(window, fg_color="transparent")
        self.scroll_detail.pack(fill="both", expand=True, padx=20, pady=5)
        
        self.refresh_detail_table()

    def refresh_detail_table(self):
        """Refresh tabel detail peminjaman"""
        for widget in self.scroll_detail.winfo_children():
            widget.destroy()

        details = PeminjamanDetail.get_by_peminjaman(db, self.current_peminjaman_id)

        if not details:
            ctk.CTkLabel(
                self.scroll_detail, 
                text="Belum ada barang yang dipinjam.", 
                text_color="gray"
            ).pack(pady=20)
            return

        weights = [1, 2, 3, 2, 2, 2]
        
        status_colors = {
            'DIPINJAM': '#F39C12',
            'KEMBALI': '#27AE60',
            'RUSAK': '#E74C3C',
            'HILANG': '#95A5A6'
        }

        for idx, item in enumerate(details):
            bg_color = "white" if idx % 2 == 0 else "#ECF0F1"
            
            row = ctk.CTkFrame(self.scroll_detail, fg_color=bg_color, corner_radius=5)
            row.pack(fill="x", pady=2)

            values = [
                idx + 1,
                item['kode_full'],
                item['nama_barang'],
                item['kondisi_saat_pinjam'] or "-",
                item['status_pengembalian']
            ]
            
            for i, val in enumerate(values):
                row.columnconfigure(i, weight=weights[i])
                
                if i == 4:  # Status column
                    status_label = ctk.CTkLabel(
                        row, 
                        text=str(val), 
                        text_color="white",
                        fg_color=status_colors.get(val, '#95A5A6'),
                        corner_radius=5,
                        width=80
                    )
                    status_label.grid(row=0, column=i, pady=10, padx=5)
                else:
                    ctk.CTkLabel(
                        row, 
                        text=str(val), 
                        text_color="#2C3E50"
                    ).grid(row=0, column=i, pady=10)

            # Action buttons
            row.columnconfigure(5, weight=weights[5])
            action_frame = ctk.CTkFrame(row, fg_color="transparent")
            action_frame.grid(row=0, column=5)

            if item['status_pengembalian'] == 'DIPINJAM':
                btn_return = ctk.CTkButton(
                    action_frame, text="Kembalikan", width=70,
                    fg_color="#3498DB",
                    font=("Arial", 11), height=24,
                    command=lambda x=item: self.open_pengembalian_form(x)
                )
                btn_return.pack(side="left", padx=2)

            btn_del = ctk.CTkButton(
                action_frame, text="Hapus", width=50,
                fg_color="#C0392B",
                font=("Arial", 11), height=24,
                command=lambda x=item: self.delete_detail(x)
            )
            btn_del.pack(side="left", padx=2)

    def open_detail_form(self):
        """Form tambah barang ke peminjaman"""
        window = ctk.CTkToplevel(self.detail_window)
        window.title("Tambah Barang")
        window.geometry("450x350")
        window.grab_set()

        ctk.CTkLabel(
            window, 
            text="Tambah Barang ke Peminjaman", 
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        # Dropdown Barang Tersedia
        ctk.CTkLabel(window, text="Pilih Barang: *").pack(anchor="w", padx=20)
        
        barang_tersedia = PeminjamanDetail.get_barang_tersedia(db)
        
        if not barang_tersedia:
            ctk.CTkLabel(
                window, 
                text="Tidak ada barang tersedia!", 
                text_color="red"
            ).pack(pady=20)
            return
        
        barang_dict = {f"{b['kode_full']} - {b['nama_barang']}": b['id'] for b in barang_tersedia}
        
        cb_barang = ctk.CTkComboBox(window, width=400, values=list(barang_dict.keys()))
        cb_barang.pack(padx=20, pady=(0, 10))

        ctk.CTkLabel(window, text="Kondisi Saat Pinjam:").pack(anchor="w", padx=20)
        entry_kondisi = ctk.CTkEntry(window, width=400, placeholder_text="Contoh: Baik, Normal, dll")
        entry_kondisi.pack(padx=20, pady=(0, 20))

        def save_detail():
            selected = cb_barang.get()
            if not selected or selected not in barang_dict:
                messagebox.showwarning("Peringatan", "Pilih barang terlebih dahulu!")
                return
            
            barang_id = barang_dict[selected]
            kondisi = entry_kondisi.get().strip()

            try:
                detail = PeminjamanDetail(
                    peminjaman_id=self.current_peminjaman_id,
                    barang_id=barang_id,
                    kondisi_saat_pinjam=kondisi if kondisi else None
                )
                ok, msg = detail.create(db)

                if ok:
                    messagebox.showinfo("Sukses", msg)
                    window.destroy()
                    self.refresh_detail_table()
                    self.refresh_peminjaman_table()
                else:
                    messagebox.showerror("Error", msg)

            except Exception as e:
                messagebox.showerror("Error", f"Gagal menyimpan: {e}")

        ctk.CTkButton(
            window, 
            text="TAMBAH BARANG", 
            fg_color="#27AE60", 
            width=400, 
            command=save_detail
        ).pack(pady=10)

    def open_pengembalian_form(self, data):
        """Form pengembalian barang"""
        window = ctk.CTkToplevel(self.detail_window)
        window.title("Pengembalian Barang")
        window.geometry("450x400")
        window.grab_set()

        ctk.CTkLabel(
            window, 
            text="Pengembalian Barang", 
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        ctk.CTkLabel(
            window, 
            text=f"Barang: {data['kode_full']} - {data['nama_barang']}", 
            font=("Arial", 12)
        ).pack(pady=(0, 20))

        ctk.CTkLabel(window, text="Status Pengembalian:").pack(anchor="w", padx=20)
        cb_status = ctk.CTkComboBox(
            window, 
            width=400, 
            values=['KEMBALI', 'RUSAK', 'HILANG']
        )
        cb_status.pack(padx=20, pady=(0, 10))
        cb_status.set('KEMBALI')

        ctk.CTkLabel(window, text="Kondisi Saat Kembali:").pack(anchor="w", padx=20)
        entry_kondisi = ctk.CTkEntry(window, width=400, placeholder_text="Contoh: Baik, Lecet, dll")
        entry_kondisi.pack(padx=20, pady=(0, 10))

        ctk.CTkLabel(window, text="Tanggal Kembali: (YYYY-MM-DD, kosongkan untuk hari ini)").pack(anchor="w", padx=20)
        entry_tanggal = ctk.CTkEntry(window, width=400)
        entry_tanggal.pack(padx=20, pady=(0, 20))
        entry_tanggal.insert(0, datetime.now().strftime("%Y-%m-%d"))

        def save_return():
            status = cb_status.get()
            kondisi = entry_kondisi.get().strip()
            tanggal_str = entry_tanggal.get().strip()

            # Validasi tanggal
            try:
                if tanggal_str:
                    tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
                else:
                    tanggal = datetime.now().date()
            except ValueError:
                messagebox.showwarning("Peringatan", "Format tanggal tidak valid! Gunakan YYYY-MM-DD")
                return

            try:
                detail = PeminjamanDetail(
                    id=data['id'],
                    status_pengembalian=status,
                    kondisi_saat_kembali=kondisi if kondisi else None,
                    tanggal_kembali=tanggal
                )
                ok, msg = detail.update(db)

                if ok:
                    messagebox.showinfo("Sukses", msg)
                    window.destroy()
                    self.refresh_detail_table()
                    self.refresh_peminjaman_table()
                else:
                    messagebox.showerror("Error", msg)

            except Exception as e:
                messagebox.showerror("Error", f"Gagal menyimpan: {e}")

        ctk.CTkButton(
            window, 
            text="SIMPAN PENGEMBALIAN", 
            fg_color="#27AE60", 
            width=400, 
            command=save_return
        ).pack(pady=10)

    def delete_detail(self, data):
        """Hapus detail peminjaman"""
        confirm = messagebox.askyesno(
            "Konfirmasi", 
            f"Yakin ingin menghapus barang '{data['nama_barang']}' dari peminjaman ini?"
        )
        if confirm:
            try:
                detail = PeminjamanDetail(id=data['id'])
                ok, msg = detail.delete(db)
                if ok:
                    self.refresh_detail_table()
                    self.refresh_peminjaman_table()
                    messagebox.showinfo("Info", msg)
                else:
                    messagebox.showerror("Error", msg)
            except Exception as e:
                messagebox.showerror("Error", f"Gagal menghapus: {e}")

    def show_log_content(self, parent_frame):
        """Menampilkan halaman log barang"""

        # Header atas
        top_frame = ctk.CTkFrame(parent_frame, fg_color="transparent")
        top_frame.pack(fill="x", pady=(0, 20))

        ctk.CTkLabel(
            top_frame, 
            text="History Log Barang", 
            font=("Arial", 20, "bold"),
            text_color="#2C3E50"
        ).pack(side="left")

        # Header tabel
        header_frame = ctk.CTkFrame(parent_frame, fg_color="#34495E", height=40)
        header_frame.pack(fill="x")

        headers = ["No", "Tanggal", "Aksi", "Barang", "Kondisi", "Keterangan"]
        weights = [1, 2, 2, 3, 2, 4]

        for i, h in enumerate(headers):
            header_frame.columnconfigure(i, weight=weights[i])
            ctk.CTkLabel(
                header_frame, 
                text=h, 
                text_color="white", 
                font=("Arial", 12, "bold")
            ).grid(row=0, column=i, pady=10, sticky="ew")

        # Scrollable Frame
        self.scroll_log = ctk.CTkScrollableFrame(parent_frame, fg_color="transparent")
        self.scroll_log.pack(fill="both", expand=True, pady=5)

        self.refresh_log_table()

    def refresh_log_table(self):
        # Bersihkan isi tabel
        for widget in self.scroll_log.winfo_children():
            widget.destroy()

        logs = LogBarang.get_all(db)

        if not logs:
            ctk.CTkLabel(
                self.scroll_log,
                text="Belum ada data log.",
                font=("Arial", 14),
                text_color="#7F8C8D"
            ).pack(pady=20)
            return

        for i, log in enumerate(logs, start=1):
            row = ctk.CTkFrame(self.scroll_log, fg_color="white")
            row.pack(fill="x", pady=3)
            print("LOGS = == ", log)

            values = [
                i,
                log["tanggal"],
                log["aksi"],
                log["nama_barang"],
                log["kondisi"],
                log["keterangan"]
            ]

            for col, val in enumerate(values):
                ctk.CTkLabel(
                    row,
                    text=str(val),
                    anchor="w",
                    font=("Arial", 12),
                    text_color="#2C3E50"
                ).grid(row=0, column=col, padx=10, pady=6, sticky="ew")

                row.columnconfigure(col, weight=1)

    def logout(self):
        self.current_user = None
        self.show_login()

if __name__ == "__main__":
    app = App()
    app.mainloop()