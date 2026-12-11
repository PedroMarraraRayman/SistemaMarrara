import os
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image

# Configurações de aparência
ctk.set_appearance_mode("dark")  # "dark", "light" ou "system"
ctk.set_default_color_theme("blue")


class SistemaApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Configuração da janela principal
        self.title("Sistema de Utilitários - Calculadora, Notas & Imagens")
        self.geometry("760x540")
        self.minsize(640, 480)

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

        self.btn_imagens = ctk.CTkButton(
            self.sidebar_frame,
            text="Imagens",
            command=self.mostrar_imagens,
        )
        self.btn_imagens.grid(row=3, column=0, padx=20, pady=10)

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
        self.frame_imagens = self.criar_frame_imagens()

        # Inicia mostrando a calculadora
        self.mostrar_calculadora()

    # ---------------- LÓGICA DE NAVEGAÇÃO ----------------
    def ocultar_telas(self):
        self.frame_calculadora.grid_forget()
        self.frame_notas.grid_forget()
        self.frame_imagens.grid_forget()

    def mostrar_calculadora(self):
        self.ocultar_telas()
        self.frame_calculadora.grid(
            row=0, column=1, sticky="nsew", padx=20, pady=20
        )

    def mostrar_notas(self):
        self.ocultar_telas()
        self.frame_notas.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

    def mostrar_imagens(self):
        self.ocultar_telas()
        self.frame_imagens.grid(
            row=0, column=1, sticky="nsew", padx=20, pady=20
        )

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

    # ---------------- TELA 3: VISUALIZADOR DE IMAGENS ----------------
    def criar_frame_imagens(self):
        frame = ctk.CTkFrame(self)
        frame.grid_rowconfigure(1, weight=1)
        frame.grid_columnconfigure(0, weight=1)

        # Estado interno do visualizador
        self.imagem_original = None
        self.ctk_imagem_atual = None
        self.lista_imagens = []
        self.indice_imagem = -1
        self.zoom_fator = 1.0
        self.angulo_rotacao = 0
        self._resize_job = None

        # Barra superior
        top_bar = ctk.CTkFrame(frame, fg_color="transparent")
        top_bar.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="ew")

        titulo = ctk.CTkLabel(
            top_bar,
            text="Visualizador de Imagens",
            font=ctk.CTkFont(size=18, weight="bold"),
        )
        titulo.pack(side="left")

        btn_girar = ctk.CTkButton(
            top_bar, text="Girar ↻", width=80, command=self.girar_imagem
        )
        btn_girar.pack(side="right", padx=(5, 0))

        btn_abrir = ctk.CTkButton(
            top_bar, text="Abrir Imagem", width=110, command=self.abrir_imagem
        )
        btn_abrir.pack(side="right", padx=5)

        # Área central onde a imagem é exibida
        self.area_imagem = ctk.CTkFrame(frame, fg_color=("gray85", "gray15"))
        self.area_imagem.grid(
            row=1, column=0, padx=10, pady=5, sticky="nsew"
        )
        self.area_imagem.bind("<Configure>", self._ao_redimensionar_area)

        self.label_imagem = ctk.CTkLabel(
            self.area_imagem,
            text="Nenhuma imagem aberta.\nClique em 'Abrir Imagem' para começar.",
            font=ctk.CTkFont(size=14),
        )
        self.label_imagem.place(relx=0.5, rely=0.5, anchor="center")

        # Barra inferior (navegação, zoom e informações)
        bottom_bar = ctk.CTkFrame(frame, fg_color="transparent")
        bottom_bar.grid(row=2, column=0, padx=10, pady=(5, 10), sticky="ew")

        btn_anterior = ctk.CTkButton(
            bottom_bar,
            text="◀",
            width=40,
            command=lambda: self.navegar_imagem(-1),
        )
        btn_anterior.pack(side="left", padx=(0, 5))

        btn_proxima = ctk.CTkButton(
            bottom_bar,
            text="▶",
            width=40,
            command=lambda: self.navegar_imagem(1),
        )
        btn_proxima.pack(side="left", padx=(0, 10))

        self.info_imagem_label = ctk.CTkLabel(
            bottom_bar, text="Sem arquivo", font=ctk.CTkFont(size=12)
        )
        self.info_imagem_label.pack(side="left", padx=5)

        btn_zoom_mais = ctk.CTkButton(
            bottom_bar,
            text="+",
            width=36,
            command=lambda: self.alterar_zoom(0.25),
        )
        btn_zoom_mais.pack(side="right", padx=(5, 0))

        btn_reset_zoom = ctk.CTkButton(
            bottom_bar, text="Reset", width=60, command=self.resetar_zoom
        )
        btn_reset_zoom.pack(side="right", padx=5)

        btn_zoom_menos = ctk.CTkButton(
            bottom_bar,
            text="-",
            width=36,
            command=lambda: self.alterar_zoom(-0.25),
        )
        btn_zoom_menos.pack(side="right", padx=5)

        return frame

    def abrir_imagem(self):
        extensoes = (".png", ".jpg", ".jpeg", ".bmp", ".gif", ".webp")
        caminho = filedialog.askopenfilename(
            title="Selecionar imagem",
            filetypes=[
                (
                    "Imagens",
                    "*.png *.jpg *.jpeg *.bmp *.gif *.webp",
                ),
                ("Todos os arquivos", "*.*"),
            ],
        )
        if not caminho:
            return

        # Carrega todas as imagens da mesma pasta para permitir navegação
        pasta = os.path.dirname(caminho)
        self.lista_imagens = sorted(
            [
                os.path.join(pasta, f)
                for f in os.listdir(pasta)
                if f.lower().endswith(extensoes)
            ]
        )

        caminho_norm = os.path.normcase(os.path.abspath(caminho))
        self.indice_imagem = 0
        for idx, item in enumerate(self.lista_imagens):
            if os.path.normcase(os.path.abspath(item)) == caminho_norm:
                self.indice_imagem = idx
                break

        self.carregar_imagem(caminho)

    def carregar_imagem(self, caminho):
        try:
            with Image.open(caminho) as img:
                self.imagem_original = img.copy()
            self.zoom_fator = 1.0
            self.angulo_rotacao = 0
            self.atualizar_exibicao_imagem()
        except Exception as e:
            messagebox.showerror(
                "Erro", f"Não foi possível abrir a imagem:\n{e}"
            )

    def navegar_imagem(self, direcao):
        if not self.lista_imagens:
            return
        self.indice_imagem = (self.indice_imagem + direcao) % len(self.lista_imagens)
        self.carregar_imagem(self.lista_imagens[self.indice_imagem])

    def girar_imagem(self):
        if self.imagem_original is None:
            return
        self.angulo_rotacao = (self.angulo_rotacao + 90) % 360
        self.atualizar_exibicao_imagem()

    def alterar_zoom(self, delta):
        if self.imagem_original is None:
            return
        self.zoom_fator = max(0.25, min(3.0, self.zoom_fator + delta))
        self.atualizar_exibicao_imagem()

    def resetar_zoom(self):
        if self.imagem_original is None:
            return
        self.zoom_fator = 1.0
        self.angulo_rotacao = 0
        self.atualizar_exibicao_imagem()

    def _ao_redimensionar_area(self, event):
        if self.imagem_original is None:
            return
        if self._resize_job is not None:
            self.after_cancel(self._resize_job)
        self._resize_job = self.after(80, self.atualizar_exibicao_imagem)

    def atualizar_exibicao_imagem(self):
        if self.imagem_original is None:
            return

        # Aplica rotação no sentido horário
        img_processada = (
            self.imagem_original.rotate(-self.angulo_rotacao, expand=True)
            if self.angulo_rotacao != 0
            else self.imagem_original
        )

        # Calcula tamanho proporcional à área disponível
        largura_area = max(self.area_imagem.winfo_width() - 20, 380)
        altura_area = max(self.area_imagem.winfo_height() - 20, 280)

        proporcao = min(
            largura_area / img_processada.width,
            altura_area / img_processada.height,
        )
        escala_final = proporcao * self.zoom_fator

        nova_largura = max(1, int(img_processada.width * escala_final))
        nova_altura = max(1, int(img_processada.height * escala_final))

        self.ctk_imagem_atual = ctk.CTkImage(
            light_image=img_processada,
            dark_image=img_processada,
            size=(nova_largura, nova_altura),
        )
        self.label_imagem.configure(image=self.ctk_imagem_atual, text="")

        # Atualiza legenda inferior com informações do arquivo
        nome_arquivo = os.path.basename(self.lista_imagens[self.indice_imagem])
        if len(nome_arquivo) > 24:
            nome_arquivo = nome_arquivo[:21] + "..."

        pos_texto = f"({self.indice_imagem + 1}/{len(self.lista_imagens)})"
        dim_texto = f"{self.imagem_original.width}x{self.imagem_original.height}"
        zoom_texto = f"{int(self.zoom_fator * 100)}%"
        self.info_imagem_label.configure(
            text=f"{nome_arquivo} {pos_texto} | {dim_texto} | {zoom_texto}"
        )


if __name__ == "__main__":
    app = SistemaApp()
    app.mainloop()