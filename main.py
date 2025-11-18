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
        self.title("CustomTkinter Layout Demo")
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

        self.label_main = ctk.CTkLabel(
            self.main,
            text="Sign Up",
            font=("Arial", 40, "bold")
        )
        self.label_main.pack(pady=(0, 35))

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

        self.firs_name = ctk.CTkEntry(self.main, placeholder_text="First Name...", **entry_style)
        self.firs_name.pack(pady=(0, 10))

        self.last_name = ctk.CTkEntry(self.main, placeholder_text="Last Name...", **entry_style)
        self.last_name.pack(pady=(0, 10))

        self.email = ctk.CTkEntry(self.main, placeholder_text="Email...", **entry_style)
        self.email.pack(pady=(0, 10))

        self.password = ctk.CTkEntry(self.main, placeholder_text="Password...", **entry_style)
        self.password.pack(pady=(0, 20))

        self.checkbox = ctk.CTkCheckBox(self.main, text="Mematuhi semua persyaratan", corner_radius=100)
        self.checkbox.pack(pady=(0, 20), anchor="w", padx=(0, 20))

        self.username = ctk.CTkEntry(self.main, placeholder_text="Mau di panggil dengan siapa...", **entry_style)
        self.username.pack(pady=(0, 20))

        self.btn_simpan = ctk.CTkButton(
            self.main,
            text="Register",
            height=45,
            width=200,
            corner_radius=8,
            command=self.handle_register
        )
        self.btn_simpan.pack(pady=(10, 0))



    def carousel_next_auto(self):
        """Autoplay slide gambar"""
        self.carousel_index = (self.carousel_index + 1) % len(self.carousel_ctk_images)
        self.label_sidebar.configure(image=self.carousel_ctk_images[self.carousel_index])
        self.after(3000, self.carousel_next_auto)


    def handle_register(self):
        first = self.firs_name.get()
        last = self.last_name.get()
        email = self.email.get()
        password = self.password.get()
        username = self.username.get()

        fullname = f"{first} {last}"

        user = User(username=username, password=password, fullname=fullname, email=email)
        user.register(db)


if __name__ == "__main__":
    App().mainloop()
