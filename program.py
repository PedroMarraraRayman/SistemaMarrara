import customtkinter as ctk
from tkinter import filedialog, messagebox

# Configurações de aparência
ctk.set_appearance_mode("dark")  # "dark", "light" ou "system"
ctk.set_default_color_theme("blue")


class SistemaApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Configuração da janela principal
        self.title("Sistema de Utilitários - Calculadora & Notas")
        self.geometry("700x500")
        self.minsize(600, 450)

        # Configuração do grid principal (1 linha, 2 colunas)
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # ================= MENU LATERAL =================
        self.sidebar_frame = ctk.CTkFrame(self, width=160, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(4, weight=1)

        self.logo_label = ctk.CTkLabel(
            self.sidebar_frame,
            text="Meu Sistema",
            font=ctk.CTkFont(size=20, weight="bold"),
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 20))

        self.btn_calc = ctk.CTkButton(
            self.sidebar_frame,
            text="Calculadora",
            command=self.mostrar_calculadora,
        )
        self.btn_calc.grid(row=1, column=0, padx=20, pady=10)

        self.btn_notas = ctk.CTkButton(
            self.sidebar_frame,
            text="Bloco de Notas",
            command=self.mostrar_notas,
        )
        self.btn_notas.grid(row=2, column=0, padx=20, pady=10)

        # Seletor de tema no rodapé do menu
        self.tema_label = ctk.CTkLabel(
            self.sidebar_frame, text="Tema:", anchor="w"
        )
        self.tema_label.grid(row=5, column=0, padx=20, pady=(10, 0))
        self.tema_option = ctk.CTkOptionMenu(
            self.sidebar_frame,
            values=["Dark", "Light", "System"],
            command=self.mudar_tema,
        )
        self.tema_option.grid(row=6, column=0, padx=20, pady=(5, 20))

        # ================= TELAS (FRAMES) =================
        self.frame_calculadora = self.criar_frame_calculadora()
        self.frame_notas = self.criar_frame_notas()

        # Inicia mostrando a calculadora
        self.mostrar_calculadora()

    # ---------------- LÓGICA DE NAVEGAÇÃO ----------------
    def mostrar_calculadora(self):
        self.frame_notas.grid_forget()
        self.frame_calculadora.grid(
            row=0, column=1, sticky="nsew", padx=20, pady=20
        )

    def mostrar_notas(self):
        self.frame_calculadora.grid_forget()
        self.frame_notas.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

    def mudar_tema(self, novo_tema):
        ctk.set_appearance_mode(novo_tema.lower())

    # ---------------- TELA 1: CALCULADORA ----------------
    def criar_frame_calculadora(self):
        frame = ctk.CTkFrame(self)

        # Configura grid interno
        for i in range(6):
            frame.grid_rowconfigure(i, weight=1)
        for j in range(4):
            frame.grid_columnconfigure(j, weight=1)

        # Visor
        self.expressao = ""
        self.visor_var = ctk.StringVar(value="0")

        visor = ctk.CTkEntry(
            frame,
            textvariable=self.visor_var,
            font=ctk.CTkFont(size=32, weight="bold"),
            justify="right",
            state="readonly",
            height=60,
        )
        visor.grid(
            row=0, column=0, columnspan=4, padx=10, pady=(10, 15), sticky="nsew"
        )

        # Botões da calculadora
        botoes = [
            ("C", 1, 0),
            ("⌫", 1, 1),
            ("%", 1, 2),
            ("/", 1, 3),
            ("7", 2, 0),
            ("8", 2, 1),
            ("9", 2, 2),
            ("*", 2, 3),
            ("4", 3, 0),
            ("5", 3, 1),
            ("6", 3, 2),
            ("-", 3, 3),
            ("1", 4, 0),
            ("2", 4, 1),
            ("3", 4, 2),
            ("+", 4, 3),
            ("0", 5, 0),
            (".", 5, 1),
            ("=", 5, 2),
        ]

        for texto, linha, coluna in botoes:
            # Destaque visual para operadores e botão de igual
            cor = (
                "#1f6aa5"
                if texto in ["/", "*", "-", "+", "="]
                else ("#a52a2a" if texto == "C" else None)
            )
            colspan = 2 if texto == "=" else 1

            btn = ctk.CTkButton(
                frame,
                text=texto,
                font=ctk.CTkFont(size=20, weight="bold"),
                fg_color=cor,
                command=lambda t=texto: self.clique_calculadora(t),
            )
            btn.grid(
                row=linha,
                column=coluna,
                columnspan=colspan,
                padx=5,
                pady=5,
                sticky="nsew",
            )

        return frame

    def clique_calculadora(self, tecla):
        if tecla == "C":
            self.expressao = ""
            self.visor_var.set("0")
        elif tecla == "⌫":
            self.expressao = self.expressao[:-1]
            self.visor_var.set(self.expressao if self.expressao else "0")
        elif tecla == "=":
            try:
                # Substitui % por /100 para cálculos simples de porcentagem
                expr_tratada = self.expressao.replace("%", "/100")
                resultado = str(eval(expr_tratada))
                self.visor_var.set(resultado)
                self.expressao = resultado
            except Exception:
                self.visor_var.set("Erro")
                self.expressao = ""
        else:
            if self.visor_var.get() == "Erro":
                self.expressao = ""
            self.expressao += str(tecla)
            self.visor_var.set(self.expressao)

    # ---------------- TELA 2: BLOCO DE NOTAS ----------------
    def criar_frame_notas(self):
        frame = ctk.CTkFrame(self)
        frame.grid_rowconfigure(1, weight=1)
        frame.grid_columnconfigure(0, weight=1)

        # Barra superior de ações das notas
        top_bar = ctk.CTkFrame(frame, fg_color="transparent")
        top_bar.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="ew")

        titulo = ctk.CTkLabel(
            top_bar,
            text="Minhas Anotações",
            font=ctk.CTkFont(size=18, weight="bold"),
        )
        titulo.pack(side="left")

        btn_limpar = ctk.CTkButton(
            top_bar,
            text="Limpar",
            width=80,
            fg_color="#a52a2a",
            hover_color="#7a1c1c",
            command=self.limpar_notas,
        )
        btn_limpar.pack(side="right", padx=(5, 0))

        btn_abrir = ctk.CTkButton(
            top_bar, text="Abrir .txt", width=90, command=self.abrir_nota
        )
        btn_abrir.pack(side="right", padx=5)

        btn_salvar = ctk.CTkButton(
            top_bar, text="Salvar .txt", width=90, command=self.salvar_nota
        )
        btn_salvar.pack(side="right", padx=5)

        # Área de texto
        self.caixa_texto = ctk.CTkTextbox(
            frame, font=ctk.CTkFont(size=15), wrap="word"
        )
        self.caixa_texto.grid(
            row=1, column=0, padx=10, pady=(5, 10), sticky="nsew"
        )

        return frame

    def limpar_notas(self):
        self.caixa_texto.delete("1.0", "end")

    def salvar_nota(self):
        conteudo = self.caixa_texto.get("1.0", "end-1c")
        if not conteudo.strip():
            messagebox.showwarning("Aviso", "A nota está vazia!")
            return

        caminho = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Arquivos de Texto", "*.txt")],
            title="Salvar anotação",
        )
        if caminho:
            with open(caminho, "w", encoding="utf-8") as arquivo:
                arquivo.write(conteudo)
            messagebox.showinfo("Sucesso", "Nota salva com sucesso!")

    def abrir_nota(self):
        caminho = filedialog.askopenfilename(
            filetypes=[("Arquivos de Texto", "*.txt")],
            title="Abrir anotação",
        )
        if caminho:
            with open(caminho, "r", encoding="utf-8") as arquivo:
                conteudo = arquivo.read()
            self.caixa_texto.delete("1.0", "end")
            self.caixa_texto.insert("1.0", conteudo)


if __name__ == "__main__":
    app = SistemaApp()
    app.mainloop()
