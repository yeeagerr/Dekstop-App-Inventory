    def show_products_content(self, parent_frame):
        """Halaman Produk - Card UI"""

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
            fg_color="#8E44AD",
            hover_color="#9B59B6",
            corner_radius=10,
            command=lambda: self.open_barang_form()
        )
        btn_add.pack(side="right")

        # Scroll frame untuk card
        self.scroll_barang = ctk.CTkScrollableFrame(
            parent_frame,
            fg_color="transparent",
        )
        self.scroll_barang.pack(fill="both", expand=True)

        self.refresh_barang_table()

    def refresh_barang_table(self):
        """Menampilkan barang dalam bentuk kartu (card UI)"""

        for widget in self.scroll_barang.winfo_children():
            widget.destroy()

        data_barang = Barang.get_all(db)

        if not data_barang:
            ctk.CTkLabel(
                self.scroll_barang, 
                text="Belum ada barang.", 
                text_color="gray"
            ).pack(pady=20)
            return

        placeholder_path = "assets/img/placeholder.jpg"

        placeholder_img = ctk.CTkImage(
                    light_image=Image.open(placeholder_path),
                    dark_image=Image.open(placeholder_path),
                    size=(160, 110)
                )

        # --- Card view, 2 kolom ---
        for i, item in enumerate(data_barang):

            card = ctk.CTkFrame(
                self.scroll_barang,
                fg_color="#7C79B7",
                corner_radius=18,
                width=450,
            )
            card.grid(row=i // 2, column=i % 2, padx=20, pady=20, sticky="n")

            img_label = ctk.CTkLabel(card, image=placeholder_img, text="")
            img_label.image = placeholder_img
            img_label.pack(pady=(10, 5))

            kode_full = f"{item['kode_prefix']}-{item['kode_barang']}"

            ctk.CTkLabel(
                card,
                text=item["nama_barang"].upper(),
                font=("Arial", 16, "bold"),
                text_color="white",
            ).pack()

            ctk.CTkLabel(
                card,
                text=f"Kategori : {item['nama_kategori']}",
                text_color="#F0F0F0",
                font=("Arial", 12),
            ).pack()

            ctk.CTkLabel(
                card,
                text=f"Kode : {kode_full}",
                text_color="#E3E3E3",
                font=("Arial", 12),
            ).pack()

            ctk.CTkLabel(
                card,
                text=f"Kondisi : {item['kondisi']}",
                text_color="#FFFFFF",
                font=("Arial", 12),
            ).pack()

            ctk.CTkLabel(
                card,
                text=f"Status : {item['status']}",
                text_color="#FFEB99",
                font=("Arial", 12, "bold"),
            ).pack(pady=(0, 10))

            action_frame = ctk.CTkFrame(card, fg_color="transparent")
            action_frame.pack(pady=8)

            ctk.CTkButton(
                action_frame,
                text="Edit",
                width=70,
                fg_color="#F39C12",
                hover_color="#D68910",
                command=lambda x=item: self.open_barang_form(x)
            ).grid(row=0, column=0, padx=5)

            ctk.CTkButton(
                action_frame,
                text="Hapus",
                width=70,
                fg_color="#C0392B",
                hover_color="#922B21",
                command=lambda x=item: self.delete_barang(x)
            ).grid(row=0, column=1, padx=5)