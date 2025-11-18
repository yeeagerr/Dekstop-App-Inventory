import customtkinter as ctk
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")
# from database import Database
# from models.kategori import Kategori

# db = Database()

# def create_kategori():
#     kategori = Kategori("jjytjfhd", "hjg", "Barang Bola")
#     kategori.create(db)
#     print("BUAT BARANG BERHASIL")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("600x400")
        self.title("Redirect Demo")
        self.configure(fg_color="white")

        self.current_frame = None
        self.show_frame(AuthFrame)

    def show_frame(self, frame_class):
        if self.current_frame is not None:
            self.current_frame.destroy()

        self.current_frame = frame_class(self)
        self.current_frame.pack(fill="both", expand=True)

class AuthFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        # === LOGO DI ATAS ===
        logo = ctk.CTkLabel(self, text="🔷", font=("Arial", 40))
        logo.pack(pady=(40, 20))

        # === FRAME BIRU ===
        main_box = ctk.CTkFrame(
            self,
            fg_color="#0056ff",  # biru seperti contoh
            corner_radius=20,
            width=330,
            height=230
        )
        main_box.pack(pady=10)
        main_box.pack_propagate(False)  # supaya ukuran tetap

        # === TOMBOL PERTAMA ===
        btn1 = ctk.CTkButton(
            main_box,
            text="Masuk Akun",
            fg_color="white",
            text_color="black",
            corner_radius=12,
            font=("Arial", 14, "bold"),
            hover_color="#f0f0f0"
        )
        btn1.pack(pady=(30, 10), ipadx=20, ipady=5)

        # === TOMBOL KEDUA ===
        btn2 = ctk.CTkButton(
            main_box,
            text="Masuk Akun",
            fg_color="white",
            text_color="black",
            corner_radius=12,
            font=("Arial", 14, "bold"),
            hover_color="#f0f0f0"
        )
        btn2.pack(pady=10, ipadx=20, ipady=5)


class LoginFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        ctk.CTkLabel(self, text="Login Page").pack(pady=20)

        ctk.CTkButton(self, text="Login", 
                      command=lambda: master.show_frame(DashboardFrame)).pack(pady=10)


class DashboardFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        ctk.CTkLabel(self, text="Dashboard Page").pack(pady=20)

        ctk.CTkButton(self, text="Logout",
                      command=lambda: master.show_frame(LoginFrame)).pack(pady=10)


if __name__ == "__main__":
    App().mainloop()
