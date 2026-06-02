import tkinter as tk
from PIL import Image, ImageTk, ImageSequence
from groq import Groq
import time

# 🔑 Cliente Groq
client = Groq(api_key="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")

MODEL = "llama-3.1-8b-instant"

# 🪟 Janela
root = tk.Tk()
root.title("Assistente IA")
root.geometry("200x350")
root.attributes("-topmost", True)
root.overrideredirect(True)

def mover(event):
    root.geometry(f"+{event.x_root}+{event.y_root}")

root.bind("<B1-Motion>", mover)

btn_fechar = tk.Button(root, text="❌", command=root.destroy, bd=0, bg="red", fg="white")
btn_fechar.place(x=170, y=0, width=30, height=30)

# 🎭 Personagem
label_img = tk.Label(root)
label_img.pack()

gif = Image.open("Adobe Express - aaaa.gif")
frames = [ImageTk.PhotoImage(frame.copy().resize((150, 150)))
          for frame in ImageSequence.Iterator(gif)]

def animar(ind=0):
    label_img.config(image=frames[ind])
    root.after(100, animar, (ind + 1) % len(frames))

animar()

# 💬 Entrada
entrada = tk.Entry(root, width=30)
entrada.pack(pady=5)

# 💬 Resposta
resposta_label = tk.Label(root, text="", wraplength=180, justify="left")
resposta_label.pack(pady=10)

# ⏱️ Controle de requisição
ultima_requisicao = 0
TEMPO_MINIMO = 5  # Groq é rápido, pode reduzir

# 🤖 Função IA
def perguntar():
    global ultima_requisicao

    texto = entrada.get().strip()
    if not texto:
        return

    agora = time.time()

    if agora - ultima_requisicao < TEMPO_MINIMO:
        resposta_label.config(text="⏳ Aguarde...")
        return

    ultima_requisicao = agora

    resposta_label.config(text="🤔 Pensando...")
    root.update()

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": "Você é um assistente útil."},
                {"role": "user", "content": texto}
            ]
        )

        resposta = response.choices[0].message.content
        resposta_label.config(text=resposta)

    except Exception as e:
        print("ERRO:", e)
        resposta_label.config(text="Erro na requisição.")

# 🔘 Botão
btn = tk.Button(root, text="Enviar", command=perguntar)
btn.pack()

# ⌨️ Enter envia
root.bind("<Return>", lambda e: perguntar())

# ❌ ESC fecha
root.bind("<Escape>", lambda e: root.destroy())

# ▶️ Loop
root.mainloop()