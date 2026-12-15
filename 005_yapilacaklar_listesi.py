import tkinter as tk

root = tk.Tk()
root.title("005 - Yapılacaklar Listesi")
ent = tk.Entry(root, width=30); ent.pack(pady=5, padx=10)
liste = tk.Listbox(root, width=35, height=10); liste.pack(pady=5)
tk.Button(root, text="Ekle", command=lambda: (liste.insert(tk.END, ent.get()), ent.delete(0, tk.END)) if ent.get() else None).pack(side=tk.LEFT, padx=20, pady=5)
tk.Button(root, text="Sil", command=lambda: liste.delete(tk.ANCHOR)).pack(side=tk.RIGHT, padx=20, pady=5)
root.mainloop()