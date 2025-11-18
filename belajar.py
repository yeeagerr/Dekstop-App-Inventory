import customtkinter as ctk
from PIL import Image

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("CustomTkinter Layout Demo")
        self.geometry("900x600")

        # ====== FRAME KIRI (Sidebar) ======
        img = ctk.CTkImage(light_image=Image.open("./assets/img/mask.png"), 
                                  dark_image=Image.open("./assets/img/mask.png"),
                                  size=(400, 600))
        
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")

        self.label_sidebar = ctk.CTkLabel(self.sidebar, text="", image=img)
        self.label_sidebar.pack(pady=20)


        # # ====== FRAME KANAN (Main content) ======
        self.main = ctk.CTkFrame(self, corner_radius=0)
        self.main.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        self.label_main = ctk.CTkLabel(self.main, text="Sign Up", font=("Arial", 20))
        self.label_main.pack(pady=20)

        # Input
        self.input_nama = ctk.CTkEntry(self.main, placeholder_text="First Name...", height=48, width=353, border_width=0, corner_radius=0)
        self.input_nama.pack(pady=7)
        
        self.input_nama_belakang = ctk.CTkEntry(self.main, placeholder_text="Last Name...", height=48, width=353, border_width=0, corner_radius=0)
        self.input_nama_belakang.pack(pady=7)

        self.email = ctk.CTkEntry(self.main, placeholder_text="Email ...", height=48, width=353, border_width=0, corner_radius=0)
        self.email.pack(pady=7)

        self.password = ctk.CTkEntry(self.main, placeholder_text="Password...", height=48, width=353, border_width=0, corner_radius=0)
        self.password.pack(pady=7)

        self.btn_simpan = ctk.CTkButton(
            self.main,
            text="Login"
        )
        self.btn_simpan.pack(pady=20)

if __name__ == "__main__":
    App().mainloop()
