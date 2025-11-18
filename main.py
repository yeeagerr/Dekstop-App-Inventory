import customtkinter as ctk
from PIL import Image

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

        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0, fg_color="white")
        self.sidebar.pack(side="left", fill="y")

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

        self.label_sidebar = ctk.CTkLabel(self.sidebar, text="", image=self.carousel_ctk_images[0])
        self.label_sidebar.pack(pady=20)

        self.after(3000, self.carousel_next_auto)

        self.main = ctk.CTkFrame(self, corner_radius=0, fg_color="white")
        self.main.pack(side="right", fill="both", expand=True, padx=40, pady=40)

        self.show_register()

    def carousel_next_auto(self):
        self.carousel_index = (self.carousel_index + 1) % len(self.carousel_ctk_images)
        self.label_sidebar.configure(image=self.carousel_ctk_images[self.carousel_index])
        self.after(3000, self.carousel_next_auto)

    def clear_main_frame(self):
        for widget in self.main.winfo_children():
            widget.destroy()


    def show_login(self):
        self.clear_main_frame()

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
            
        user = True
        if user:
            self.status_label_login.configure(text="Login berhasil!", text_color="green")
            self.after(1000, self.show_dashboard, user)
        else:
            self.status_label_login.configure(text="Email atau password salah!")

    def handle_register(self):
        first = self.first_name.get()
        last = self.last_name.get()
        email = self.email_register.get()
        password = self.password_register.get()
        username = self.username.get()

        # Validation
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

    def show_dashboard(self, user):
        self.clear_main_frame()

        welcome_label = ctk.CTkLabel(
            self.main,
            text=f"Selamat Datang, {user.fullname}!",
            font=("Arial", 32, "bold")
        )
        welcome_label.pack(pady=(100, 20))

        email_label = ctk.CTkLabel(
            self.main,
            text=f"Email: {user.email}",
            font=("Arial", 18)
        )
        email_label.pack(pady=(0, 10))

        username_label = ctk.CTkLabel(
            self.main,
            text=f"Username: {user.username}",
            font=("Arial", 18)
        )
        username_label.pack(pady=(0, 30))

        btn_logout = ctk.CTkButton(
            self.main,
            text="Logout",
            height=45,
            width=150,
            corner_radius=8,
            command=self.show_welcome_screen
        )
        btn_logout.pack(pady=20)


if __name__ == "__main__":
    app = App()
    app.mainloop()