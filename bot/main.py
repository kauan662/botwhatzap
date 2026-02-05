from fastapi import FastAPI, Request
from pywa import WhatsApp
from pywa.types import Message
import os

app = FastAPI()

wa = WhatsApp(
    token=os.getenv("WA_TOKEN"),
    phone_id=os.getenv("WA_PHONE_ID")
)

@wa.on_message()
def responder(msg: Message):
    texto = msg.text.lower()

    if "oi" in texto:
        msg.reply("Olá! 👋 Sou seu agente no WhatsApp rodando no Railway.")
    elif "menu" in texto:
        msg.reply("📌 Menu:\n1 - Sobre\n2 - Ajuda")
    else:
        msg.reply("Não entendi 🤔 Digite *menu*.")

@app.post("/webhook")
async def webhook(req: Request):
    data = await req.json()
    wa.process_webhook(data)
    return {"status": "ok"}
