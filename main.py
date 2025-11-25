import customtkinter as ctk
from PIL import Image
from types import SimpleNamespace

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

from database import Database
from models.kategori import Kategori
from models.user import User

db = Database()

def create_kategori():
    kategori = Kategori("jjytjfhd", "hjg", "Barang Bola")
    kategori.create(db)
    print("BUAT BARANG BERHASIL")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Aplikasi Saya")
        self.geometry("900x600")
        self.configure(fg_color="white")
        
        self.current_user = None

        self.main_container = ctk.CTkFrame(self, corner_radius=0, fg_color="white")
        self.main_container.pack(fill="both", expand=True)

        self.carousel_images = [
            "./assets/img/mask.png",
            "./assets/img/image2.png",
            "./assets/img/image3.png",
        ]

        self.carousel_index = 0
        self.carousel_ctk_images = []

        for path in self.carousel_images:
            img = ctk.CTkImage(
                light_image=Image.open(path),
                dark_image=Image.open(path),
                size=(400, 600)
            )
            self.carousel_ctk_images.append(img)

        self.show_register()

    def carousel_next_auto(self):
        self.carousel_index = (self.carousel_index + 1) % len(self.carousel_ctk_images)
        self.label_sidebar.configure(image=self.carousel_ctk_images[self.carousel_index])
        self.after(3000, self.carousel_next_auto)

    def clear_main_frame(self):
        for widget in self.main_container.winfo_children():
            widget.destroy()

    def setup_login_register_layout(self):
        """Setup layout untuk login dan register"""
        self.sidebar = ctk.CTkFrame(self.main_container, width=200, corner_radius=0, fg_color="white")
        self.sidebar.pack(side="left", fill="y")

        self.label_sidebar = ctk.CTkLabel(self.sidebar, text="", image=self.carousel_ctk_images[0])
        self.label_sidebar.pack(pady=20)

        self.after(3000, self.carousel_next_auto)

        self.main = ctk.CTkFrame(self.main_container, corner_radius=0, fg_color="white")
        self.main.pack(side="right", fill="both", expand=True, padx=40, pady=40)

    def show_login(self):
        self.clear_main_frame()
        self.setup_login_register_layout()

        self.label_main = ctk.CTkLabel(
            self.main,
            text="Login",
            font=("Arial", 40, "bold")
        )
        self.label_main.pack(pady=(20, 35))

        entry_style = {
            "height": 48,
            "width": 353,
            "border_width": 1,
            "corner_radius": 0,
            "fg_color": "#F1F1F1",
            "text_color": "black",
            "placeholder_text_color": "#888",
            "border_color": "black"
        }

        self.email_login = ctk.CTkEntry(self.main, placeholder_text="Email...", **entry_style)
        self.email_login.pack(pady=(0, 15))

        self.password_login = ctk.CTkEntry(self.main, placeholder_text="Password...", show="*", **entry_style)
        self.password_login.pack(pady=(0, 20))

        self.btn_login = ctk.CTkButton(
            self.main,
            text="Login",
            height=45,
            width=200,
            corner_radius=8,
            command=self.handle_login
        )
        self.btn_login.pack(pady=(10, 10))
        
        self.btn_register_redirect = ctk.CTkButton(
            self.main,
            text="Belum punya akun? Register",
            height=35,
            width=200,
            corner_radius=8,
            fg_color="transparent",
            text_color="blue",
            hover_color="#F0F0F0",
            command=self.show_register
        )
        self.btn_register_redirect.pack(pady=(5, 0))
        
        self.status_label_login = ctk.CTkLabel(self.main, text="", text_color="red")
        self.status_label_login.pack(pady=(10, 0))

        self.email_login.focus()

    def show_register(self):
        self.clear_main_frame()
        self.setup_login_register_layout()

        self.label_main = ctk.CTkLabel(
            self.main,
            text="Sign Up",
            font=("Arial", 40, "bold")
        )
        self.label_main.pack(pady=(20, 25))

        entry_style = {
            "height": 48,
            "width": 353,
            "border_width": 1,
            "corner_radius": 0,
            "fg_color": "#F1F1F1",
            "text_color": "black",
            "placeholder_text_color": "#888",
            "border_color": "black"
        }

        self.first_name = ctk.CTkEntry(self.main, placeholder_text="First Name...", **entry_style)
        self.first_name.pack(pady=(0, 10))

        self.last_name = ctk.CTkEntry(self.main, placeholder_text="Last Name...", **entry_style)
        self.last_name.pack(pady=(0, 10))

        self.email_register = ctk.CTkEntry(self.main, placeholder_text="Email...", **entry_style)
        self.email_register.pack(pady=(0, 10))

        self.password_register = ctk.CTkEntry(self.main, placeholder_text="Password...", show="*", **entry_style)
        self.password_register.pack(pady=(0, 15))

        self.checkbox = ctk.CTkCheckBox(self.main, text="Mematuhi semua persyaratan", corner_radius=100)
        self.checkbox.pack(pady=(0, 15), anchor="w", padx=(70, 20))

        self.username = ctk.CTkEntry(self.main, placeholder_text="Mau di panggil dengan siapa...", **entry_style)
        self.username.pack(pady=(0, 20))

        self.btn_register = ctk.CTkButton(
            self.main,
            text="Register",
            height=45,
            width=200,
            corner_radius=8,
            command=self.handle_register
        )
        self.btn_register.pack(pady=(10, 10))
        
        self.btn_login_redirect = ctk.CTkButton(
            self.main,
            text="Sudah punya akun? Login",
            height=35,
            width=200,
            corner_radius=8,
            fg_color="transparent",
            text_color="blue",
            hover_color="#F0F0F0",
            command=self.show_login
        )
        self.btn_login_redirect.pack(pady=(5, 0))
        
        self.status_label_register = ctk.CTkLabel(self.main, text="", text_color="red")
        self.status_label_register.pack(pady=(10, 0))

        self.first_name.focus()

    def handle_login(self):
        email = self.email_login.get()
        password = self.password_login.get()
        
        if not email or not password:
            self.status_label_login.configure(text="Email dan password harus diisi!")
            return
            
        query_find_user = "SELECT * FROM users where email = %s AND password = %s " 
        findUser = db.fetch_one(query_find_user, (email, password))
        
        if findUser:
            user = SimpleNamespace(**findUser)
            self.current_user = user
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
            result = user.register(db)
            if result:
                self.status_label_register.configure(text="Registrasi berhasil!", text_color="green")
                self.after(2000, self.show_login)
            else:
                self.status_label_register.configure(text="Registrasi gagal! Email mungkin sudah terdaftar.")
        except Exception as e:
            self.status_label_register.configure(text=f"Error: {str(e)}")

    def show_dashboard(self):
        """Menampilkan dashboard dengan sidebar yang berbeda"""
        self.clear_main_frame()
        
        dashboard_container = ctk.CTkFrame(self.main_container, corner_radius=0, fg_color="white")
        dashboard_container.pack(fill="both", expand=True)
        
        sidebar_dashboard = ctk.CTkFrame(
            dashboard_container, 
            width=250, 
            corner_radius=0, 
            fg_color="#2C3E50"
        )
        sidebar_dashboard.pack(side="left", fill="y")
        sidebar_dashboard.pack_propagate(False)
        
        sidebar_header = ctk.CTkFrame(sidebar_dashboard, fg_color="#34495E", height=100)
        sidebar_header.pack(fill="x", padx=10, pady=10)
        sidebar_header.pack_propagate(False)
        
        welcome_label_sidebar = ctk.CTkLabel(
            sidebar_header,
            text=f"Halo, {self.current_user.username}!",
            font=("Arial", 16, "bold"),
            text_color="white"
        )
        welcome_label_sidebar.pack(pady=20)
        
        menu_items = [
            ("Dashboard"  , "dashboard"),
            ("Kategori"   , "analytics"),
            ("Users"      , "users"),
            ("Barang"     , "products"),
            ("Peminjaman" , "settings"),
        ]
        
        self.sidebar_buttons = {}
        
        for text, key in menu_items:
            btn = ctk.CTkButton(
                sidebar_dashboard,
                text=text,
                fg_color="transparent",
                hover_color="#34495E",
                anchor="w",
                font=("Arial", 14),
                height=45,
                command=lambda k=key: self.show_dashboard_content(k)
            )
            btn.pack(fill="x", padx=10, pady=5)
            self.sidebar_buttons[key] = btn
        
        logout_frame = ctk.CTkFrame(sidebar_dashboard, fg_color="transparent")
        logout_frame.pack(side="bottom", fill="x", padx=10, pady=20)
        
        btn_logout_sidebar = ctk.CTkButton(
            logout_frame,
            text="🚪 Logout",
            fg_color="#E74C3C",
            hover_color="#C0392B",
            command=self.logout
        )
        btn_logout_sidebar.pack(fill="x")
        
        self.content_area = ctk.CTkFrame(dashboard_container, corner_radius=0, fg_color="#ECF0F1")
        self.content_area.pack(side="right", fill="both", expand=True)
        
        self.show_dashboard_content("dashboard")

    def show_dashboard_content(self, content_type):
        """Menampilkan konten berdasarkan tipe yang dipilih"""
        for widget in self.content_area.winfo_children():
            widget.destroy()
        
        for key, btn in self.sidebar_buttons.items():
            if key == content_type:
                btn.configure(fg_color="#34495E")
            else:
                btn.configure(fg_color="transparent")
        
        header_frame = ctk.CTkFrame(self.content_area, fg_color="white", height=80)
        header_frame.pack(fill="x", padx=20, pady=20)
        header_frame.pack_propagate(False)
        
        content_titles = {
            "dashboard": "Dashboard Utama",
            "analytics": "Analytics & Reports",
            "users": "Manajemen Pengguna",
            "products": "Manajemen Produk",
            "settings": "Pengaturan Sistem"
        }
        
        title_label = ctk.CTkLabel(
            header_frame,
            text=content_titles.get(content_type, "Dashboard"),
            font=("Arial", 24, "bold")
        )
        title_label.pack(side="left", padx=30, pady=20)
        
        content_frame = ctk.CTkFrame(self.content_area, fg_color="transparent")
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        if content_type == "dashboard":
            self.show_dashboard_main(content_frame)
        elif content_type == "analytics":
            self.show_analytics_content(content_frame)
        elif content_type == "users":
            self.show_users_content(content_frame)
        elif content_type == "products":
            self.show_products_content(content_frame)
        elif content_type == "settings":
            self.show_settings_content(content_frame)

    def show_dashboard_main(self, parent_frame):
        """Konten dashboard utama"""
        welcome_card = ctk.CTkFrame(parent_frame, fg_color="white", corner_radius=10)
        welcome_card.pack(fill="x", pady=10)
        
        welcome_text = ctk.CTkLabel(
            welcome_card,
            text=f"Selamat datang di Dashboard, {self.current_user.fullname}!",
            font=("Arial", 18, "bold"),
            text_color="#2C3E50"
        )
        welcome_text.pack(padx=20, pady=20, anchor="w")
        
        stats_frame = ctk.CTkFrame(parent_frame, fg_color="transparent")
        stats_frame.pack(fill="x", pady=20)
        
        stats_data = [
            ("Total Users", "1,234", "#3498DB"),
            ("Products", "567", "#2ECC71"),
            ("Orders", "89", "#E74C3C"),
            ("Revenue", "₹12.3M", "#F39C12")
        ]
        
        for i, (title, value, color) in enumerate(stats_data):
            stat_card = ctk.CTkFrame(stats_frame, fg_color="white", corner_radius=10)
            stat_card.grid(row=0, column=i, padx=10, sticky="ew")
            stats_frame.columnconfigure(i, weight=1)
            
            value_label = ctk.CTkLabel(
                stat_card,
                text=value,
                font=("Arial", 24, "bold"),
                text_color=color
            )
            value_label.pack(padx=20, pady=(20, 5))
            
            title_label = ctk.CTkLabel(
                stat_card,
                text=title,
                font=("Arial", 12),
                text_color="#7F8C8D"
            )
            title_label.pack(padx=20, pady=(0, 20))

    def show_analytics_content(self, parent_frame):
        """Konten ANALISIS WOI"""
        content_label = ctk.CTkLabel(
            parent_frame,
            text="Analytics & Reports Content",
            font=("Arial", 18),
            text_color="#2C3E50"
        )
        content_label.pack(pady=50)

    def show_users_content(self, parent_frame):
        """Konten manajemen users"""
        content_label = ctk.CTkLabel(
            parent_frame,
            text="User Management Content",
            font=("Arial", 18),
            text_color="#2C3E50"
        )
        content_label.pack(pady=50)

    def show_products_content(self, parent_frame):
        """Konten manajemen products"""
        content_label = ctk.CTkLabel(
            parent_frame,
            text="Product Management Content",
            font=("Arial", 18),
            text_color="#2C3E50"
        )
        content_label.pack(pady=50)

    def show_settings_content(self, parent_frame):
        """Konten settings"""
        content_label = ctk.CTkLabel(
            parent_frame,
            text="System Settings Content",
            font=("Arial", 18),
            text_color="#2C3E50"
        )
        content_label.pack(pady=50)

    def logout(self):
        """Logout dan kembali ke login"""
        self.current_user = None
        self.show_login()


if __name__ == "__main__":
    app = App()
    app.mainloop()
