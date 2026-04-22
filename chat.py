import customtkinter as ctk
import time

# Configuração da janela
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ChatBotGUI(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Meu Chatbot Python")
        self.geometry("450x600")

        # Configuração de Grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Área de texto (Chat)
        self.chat_area = ctk.CTkTextbox(self, width=430, height=350)
        self.chat_area.grid(row=0, column=0, padx=10, pady=(10, 0), sticky="nsew")
        self.chat_area.configure(state="disabled")

        # --- SEÇÃO DE PERGUNTAS PRÉ-PRONTAS ---
        self.frame_sugestoes = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_sugestoes.grid(row=1, column=0, padx=10, pady=5, sticky="w")

        perguntas = ["Oi!", "Quem é você?", "Ajuda", "Tchau"]
        
        for i, pergunta in enumerate(perguntas):
            btn = ctk.CTkButton(
                self.frame_sugestoes, 
                text=pergunta, 
                width=80, 
                height=24,
                font=("Arial", 11),
                command=lambda p=pergunta: self.enviar_pronta(p)
            )
            btn.grid(row=0, column=i, padx=5)

        # Container para Entrada e Botão
        self.input_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.input_frame.grid(row=2, column=0, padx=10, pady=10, sticky="ew")
        self.input_frame.grid_columnconfigure(0, weight=1)

        # Campo de entrada
        self.entry = ctk.CTkEntry(self.input_frame, placeholder_text="Digite sua mensagem...")
        self.entry.grid(row=0, column=0, padx=(0, 10), sticky="ew")
        self.entry.bind("<Return>", lambda e: self.enviar())

        # Botão enviar
        self.button = ctk.CTkButton(self.input_frame, text="Enviar", command=self.enviar, width=80)
        self.button.grid(row=0, column=1)

        self.exibir_mensagem("Bot", "Olá! Como posso te ajudar hoje?")

    def exibir_mensagem(self, sender, message):
        self.chat_area.configure(state="normal")
        self.chat_area.insert("end", f"{sender}: {message}\n\n")
        self.chat_area.configure(state="disabled")
        self.chat_area.see("end")

    def remover_ultima_linha(self):
        """Remove a linha de 'Bot está digitando...'"""
        self.chat_area.configure(state="normal")
        # Deleta do final do texto até o início da última linha inserida
        self.chat_area.delete("end-3l", "end") 
        self.chat_area.configure(state="disabled")

    def simular_digitacao(self, mensagem_final):
        # 1. Exibe os pontinhos
        self.exibir_mensagem("Bot", "Digitando...")
        
        # 2. Aguarda 1.5 segundos (simulando pensamento)
        # Usamos o .after do próprio Tkinter para não travar a janela
        self.after(1500, lambda: self.finalizar_resposta(mensagem_final))

    def finalizar_resposta(self, mensagem_final):
        # 3. Remove o "Digitando..." e coloca a resposta real
        self.remover_ultima_linha()
        self.exibir_mensagem("Bot", mensagem_final)

    def lógica_do_bot(self, msg):
        msg = msg.lower()
        if "oi" in msg or "olá" in msg:
            return "Opa! Tudo certo por aqui, e com você?"
        elif "quem é você" in msg:
            return "Sou um chatbot básico feito com CustomTkinter!"
        elif "ajuda" in msg:
            return "Eu posso responder coisas simples. Tente me dar um 'oi'!"
        elif "tchau" in msg:
            return "Até mais! Foi bom conversar com você. 👋"
        elif "como você está" in msg:
            return "Estou ótimo, obrigado por perguntar! E você?"
        elif "estou bem também" in msg:
            return "Que ótimo ouvir isso! 😊"
        else:
            return "Poxa, ainda não sei responder isso. 😅"

    def enviar_pronta(self, texto):
        self.exibir_mensagem("Você", texto)
        resposta = self.lógica_do_bot(texto)
        self.simular_digitacao(resposta)

    def enviar(self):
        user_text = self.entry.get()
        if user_text:
            self.exibir_mensagem("Você", user_text)
            self.entry.delete(0, "end")
            
            resposta = self.lógica_do_bot(user_text)
            self.simular_digitacao(resposta)

if __name__ == "__main__":
    app = ChatBotGUI()
    app.mainloop()