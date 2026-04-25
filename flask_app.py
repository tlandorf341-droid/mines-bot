from flask import Flask, request
import requests
import hashlib
import random

TOKEN = "8654740249:AAGIVpaOdF27Xz1QRyFn0KBar21DlgIEFwA"
URL = f"https://api.telegram.org/bot{TOKEN}"

app = Flask(__name__)

def get_safe_cells(chat_id):
    data = f"{chat_id}_mines_3"
    hash_digest = hashlib.sha256(data.encode()).hexdigest()
    
    all_cells = []
    for row in range(1, 6):
        for col in range(1, 6):
            all_cells.append((row, col))
    
    random.seed(hash_digest[:8])
    random.shuffle(all_cells)
    
    safe = all_cells[:3]
    safe.sort()
    return safe

@app.route(f"/{TOKEN}", methods=["POST"])
def webhook():
    data = request.get_json()
    if not data or "message" not in data:
        return "ok", 200
    
    chat_id = data["message"]["chat"]["id"]
    text = data["message"].get("text", "")
    
    if text == "/start":
        reply = "🎰 MINES SIGNAL BOT\n\nПолучи сигнал ДО начала игры:\n/mines"
        requests.post(f"{URL}/sendMessage", json={"chat_id": chat_id, "text": reply})
        return "ok", 200
    
    if text == "/mines":
        safe = get_safe_cells(chat_id)
        
        msg = "💣 СИГНАЛ ДЛЯ MINES (3 МИНЫ)\n\n"
        msg += "Клетки считаются СЛЕВА НАПРАВО:\n"
        msg += "1 клетка — самая левая\n"
        msg += "5 клетка — самая правая\n\n"
        msg += "Пример: 1 ряд, 5 клетка = самая правая клетка в первом ряду\n\n"
        msg += "Открывай эти клетки:\n\n"
        msg += f"🔹 {safe[0][0]} ряд, {safe[0][1]} клетка (слева направо)\n"
        msg += f"🔹 {safe[1][0]} ряд, {safe[1][1]} клетка (слева направо)\n"
        msg += f"🔹 {safe[2][0]} ряд, {safe[2][1]} клетка (слева направо)\n\n"
        msg += "👉 СНАЧАЛА получи сигнал, ПОТОМ начинай игру\n"
        msg += "👉 Открывай ТОЛЬКО эти клетки"
        
        requests.post(f"{URL}/sendMessage", json={"chat_id": chat_id, "text": msg})
        return "ok", 200
    
    return "ok", 200

@app.route("/")
def home():
    return "OK"
