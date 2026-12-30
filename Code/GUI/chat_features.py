import tkinter as tk
from tkinter import simpledialog

ME = "Khiem"
messages = []      
reply_to = None    

def show(msg):
    messages.append(msg)
    text = f"{msg['sender']} -> {msg['receiver']}: {msg['content']}"
    if msg["forwarded_from"]:
        text = f"[Chuyển tiếp từ {msg['forwarded_from']}] " + text
    if msg["reply_to"]:
        old = next((m for m in messages if m["id"] == msg["reply_to"]), None)
        if old:
            text = f"[Trả lời {old['sender']}: {old['content'][:20]}] " + text
    box.insert(tk.END, text)

def send_message(content, receiver, reply=None, forwarded=None):
    msg = {"type": "chat", "id": len(messages) + 1, "sender": ME,
           "receiver": receiver, "content": content,
           "reply_to": reply, "forwarded_from": forwarded}
    show(msg)  

def selected():
    pick = box.curselection()
    return messages[pick[0]] if pick else None

def on_send():
    global reply_to
    content = entry.get().strip()
    if content:
        send_message(content, "Tu", reply=reply_to)
        entry.delete(0, tk.END)
        reply_to = None
        status.config(text="")

def on_reply():
    global reply_to
    msg = selected()
    if msg:
        reply_to = msg["id"]
        status.config(text=f"Đang trả lời: {msg['content'][:30]}")

def on_forward():
    msg = selected()
    if msg:
        name = simpledialog.askstring("Chuyển tiếp", "Gửi cho ai?")
        if name:
            author = msg["forwarded_from"] or msg["sender"]
            send_message(msg["content"], name, forwarded=author)

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Demo Reply - Forward - Emoji")

    box = tk.Listbox(root, width=80, height=15)
    box.pack()
    status = tk.Label(root, text="")
    status.pack()
    entry = tk.Entry(root, width=60)
    entry.pack()

    bar = tk.Frame(root)
    bar.pack()
    for e in ["😀", "😂", "😍", "😢", "👍"]:
        tk.Button(bar, text=e,
                command=lambda e=e: entry.insert(tk.INSERT, e)).pack(side=tk.LEFT)

    tk.Button(root, text="Gửi", command=on_send).pack()
    tk.Button(root, text="Reply", command=on_reply).pack()
    tk.Button(root, text="Forward", command=on_forward).pack()

    root.mainloop()
