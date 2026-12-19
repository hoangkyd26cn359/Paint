import tkinter as tk
from tkinter import colorchooser

MAU = {"ve": "#000000", "vien": "#000000", "to": "#e74c3c", "nen": "#ffffff"}
cong_cu, x_cu, y_cu, hinh_tam = "but", 0, 0, None
lich_su, net_hien_tai = [], []

def tao_giay(kt):
    w, h = kt.split("x")
    canvas.delete("all")
    canvas.config(width=int(w), height=int(h), bg=MAU["nen"])
    lich_su.clear()

def quay_lai():
    if lich_su:
        for id_hinh in lich_su.pop():
            canvas.delete(id_hinh)

def chon_cc(loai):
    global cong_cu
    cong_cu = loai
    for ma, nut in nut_cc.items():
        nut.config(relief=tk.SUNKEN if ma == loai else tk.RAISED, bg="#aed6f1" if ma == loai else "#f8f9f9")

def chon_mau(loai):
    ma = colorchooser.askcolor(initialcolor=MAU[loai])[1]
    if ma:
        MAU[loai] = ma
        o_mau[loai].config(bg=ma)

def bat_dau(e):
    global x_cu, y_cu, hinh_tam, net_hien_tai
    x_cu, y_cu, hinh_tam, net_hien_tai = e.x, e.y, None, []

def keo_chuot(e):
    global x_cu, y_cu, hinh_tam
    co, k = thanh_co.get(), kieu_var.get()
    if cong_cu == "but":
        net_hien_tai.append(canvas.create_line(x_cu, y_cu, e.x, e.y, width=co, fill=MAU["ve"], capstyle=tk.ROUND, smooth=True))
        x_cu, y_cu = e.x, e.y
        return
    if hinh_tam:
        canvas.delete(hinh_tam)
    v = MAU["to"] if k == "Tô" else MAU["vien"]
    r = "" if k == "Viền" else MAU["to"]
    if cong_cu == "tay":
        hinh_tam = canvas.create_rectangle(x_cu, y_cu, e.x, e.y, outline="#e74c3c", dash=(4, 2))
    elif cong_cu == "thang":
        hinh_tam = canvas.create_line(x_cu, y_cu, e.x, e.y, width=co, fill=MAU["ve"])
    elif cong_cu == "vuong":
        hinh_tam = canvas.create_rectangle(x_cu, y_cu, e.x, e.y, width=co, outline=v, fill=r)
    elif cong_cu == "tron":
        hinh_tam = canvas.create_oval(x_cu, y_cu, e.x, e.y, width=co, outline=v, fill=r)
    elif cong_cu == "tam_giac":
        hinh_tam = canvas.create_polygon((x_cu + e.x) / 2, y_cu, x_cu, e.y, e.x, e.y, width=co, outline=v, fill=r)

def tha_chuot(e):
    global hinh_tam
    if cong_cu == "tay" and hinh_tam:
        canvas.delete(hinh_tam)
        hinh_tam = canvas.create_rectangle(x_cu, y_cu, e.x, e.y, fill=MAU["nen"], outline=MAU["nen"])
    if hinh_tam:
        lich_su.append([hinh_tam])
    elif net_hien_tai:
        lich_su.append(net_hien_tai)
    hinh_tam = None

root = tk.Tk()
root.title("Paint Mini")
thanh = tk.Frame(root, bg="#2c3e50", pady=5, padx=5)
thanh.pack(fill=tk.X)

nut_cc = {}
for ma, ten in [("but", "Bút"), ("tay", "Tẩy"), ("thang", "/"), ("vuong", "[]"), ("tron", "O"), ("tam_giac", "/\\")]:
    nut_cc[ma] = tk.Button(thanh, text=ten, bg="#f8f9f9", padx=5, command=lambda m=ma: chon_cc(m))
    nut_cc[ma].pack(side=tk.LEFT, padx=1)
kieu_var = tk.StringVar(value="Tô + Viền")
tk.OptionMenu(thanh, kieu_var, "Tô + Viền", "Tô", "Viền").pack(side=tk.LEFT, padx=4)

o_mau = {}
for ma, ten in [("ve", "Vẽ"), ("vien", "Viền"), ("to", "Tô")]:
    tk.Button(thanh, text=ten, command=lambda m=ma: chon_mau(m)).pack(side=tk.LEFT, padx=(3, 1))
    o_mau[ma] = tk.Label(thanh, bg=MAU[ma], width=2, relief=tk.SUNKEN)
    o_mau[ma].pack(side=tk.LEFT, padx=(0, 3))

thanh_co = tk.Scale(thanh, from_=1, to=20, orient=tk.HORIZONTAL, bg="#2c3e50", fg="white", highlightthickness=0, length=55)
thanh_co.set(2)
thanh_co.pack(side=tk.LEFT, padx=2)
co_giay = tk.StringVar(value="800x600")
tk.OptionMenu(thanh, co_giay, "640x480", "800x600", "1024x768", "1280x720", command=tao_giay).pack(side=tk.LEFT, padx=3)
tk.Button(thanh, text="Xóa hết", bg="#e74c3c", fg="white", command=lambda: tao_giay(co_giay.get())).pack(side=tk.RIGHT, padx=2)
tk.Button(thanh, text="Quay lại", bg="#f39c12", fg="white", command=quay_lai).pack(side=tk.RIGHT, padx=2)

canvas = tk.Canvas(root, bg=MAU["nen"], width=800, height=600, cursor="crosshair")
canvas.pack(padx=10, pady=10, expand=True)
chon_cc("but")
canvas.bind("<Button-1>", bat_dau)
canvas.bind("<B1-Motion>", keo_chuot)
canvas.bind("<ButtonRelease-1>", tha_chuot)
root.bind("<Control-z>", lambda e: quay_lai())
root.mainloop()