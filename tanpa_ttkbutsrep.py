import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import matplotlib.pyplot as plt
import time
import logging
import os

logging.basicConfig(
    filename="log_knapsack.txt",
    level=logging.INFO,
    format="%(asctime)s — %(levelname)s — %(message)s"
)

logging.info("Program dimulai.")

try:
    df = pd.read_csv("dataset_knapsack_harga.csv")
    logging.info("Dataset berhasil dibaca.")
except:
    logging.error("Dataset tidak ditemukan.")
    raise FileNotFoundError("dataset_knapsack_harga.csv tidak ditemukan!")

items = df["name"].tolist()
values = df["protein_per_100g"].tolist()
weights = df["harga_per_100g"].tolist()
n = len(items)

def rupiah(x):
    try:
        return f"Rp {int(x):,}".replace(",", ".")
    except:
        return "-"

logging.info("=== DATASET ===")
for i in range(n):
    logging.info(f"{items[i]} — Protein {values[i]} — Harga {weights[i]}")

def knapsack_dp(W):
    logging.info(f"Menjalankan DP dengan kapasitas {W}.")

    start_time = time.time()

    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(W + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    dp[i - 1][w - int(weights[i - 1])] + values[i - 1]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    
    chosen = []
    res = dp[n][W]
    w = W
    for i in range(n, 0, -1):
        if res != dp[i - 1][w]:
            chosen.append(items[i - 1])
            res -= values[i - 1]
            w -= int(weights[i - 1])

    exec_time = time.time() - start_time

    logging.info(f"Hasil DP: protein={dp[n][W]}, waktu={exec_time}")

    return dp, dp[n][W], chosen, exec_time

def show_dp_table(dp):
    table_win = tk.Toplevel()
    table_win.title("DP Table (0/1 Knapsack) — Sangat Besar!")
    table_win.geometry("1000x700")

    text = scrolledtext.ScrolledText(table_win, width=140, height=40, font=("Courier", 8))
    text.pack()

    text.insert(tk.END, "=== DP TABLE (Matrix) ===\n\n")
    for row in dp:
        text.insert(tk.END, str(row) + "\n")

    logging.info("DP Table ditampilkan ke GUI.")

# ================================================================
#  FRACTIONAL KNAPSACK (GREEDY)
# ================================================================

def greedy_fractional(W):
    logging.info(f"Menjalankan Greedy dengan kapasitas {W}.")

    start_time = time.time()

    ratio = [(values[i] / weights[i], items[i], values[i], weights[i]) for i in range(n)]
    ratio.sort(reverse=True)

    total_value = 0
    remaining = W
    chosen = []

    for r, name, val, wt in ratio:
        if remaining == 0:
            break

        if wt <= remaining:
            chosen.append((name, val, wt, 1.0))
            remaining -= wt
            total_value += val
        else:
            fraction = remaining / wt
            chosen.append((name, val, wt, fraction))
            total_value += val * fraction
            remaining = 0

    exec_time = time.time() - start_time

    logging.info(f"Hasil Greedy: protein={total_value}, waktu={exec_time}")

    return total_value, chosen, exec_time

# ================================================================
# TAMPILKAN GRAFIK PERBANDINGAN PROTEIN
# ================================================================
def show_graph(dp_value, greedy_value):
    plt.figure(figsize=(6, 4))
    plt.bar(["DP", "Greedy"], [dp_value, greedy_value], color=["blue", "green"])
    plt.ylabel("Total Protein (gram)")
    plt.title("Perbandingan Total Protein: DP vs Greedy")
    plt.show()

# ================================================================
# TAMPILKAN GRAFIK WAKTU EKSEKUSI
# ================================================================
def show_time_graph(dp_time, greedy_time):
    plt.figure(figsize=(6, 4))
    plt.bar(["DP", "Greedy"], [dp_time, greedy_time], color=["orange", "purple"])
    plt.ylabel("Waktu Eksekusi (detik)")
    plt.title("Perbandingan Waktu Eksekusi Algoritma")
    plt.show()

# ================================================================
# TAMPILKAN DATASET VIEWER
# ================================================================
def view_dataset():
    win = tk.Toplevel()
    win.title("Dataset Viewer")
    win.geometry("700x400")

    text = scrolledtext.ScrolledText(win, width=100, height=20, font=("Courier", 10))
    text.pack()

    text.insert(tk.END, df.to_string())

# ================================================================
# INFORMASI ANALISIS BIG-O
# ================================================================
def show_big_o():
    msg = (
        "=== ANALISIS BIG-O ===\n\n"
        "1. Dynamic Programming (0/1 Knapsack)\n"
        "   Time Complexity:  O(nW)\n"
        "   Space Complexity: O(nW)\n"
        "   • Seluruh tabel DP dihitung\n"
        "   • Optimal 100%\n\n"
        "2. Fractional Greedy\n"
        "   Time Complexity:  O(n log n)\n"
        "   Space Complexity: O(n)\n"
        "   • Cepat, tapi tidak optimal untuk kasus 0/1\n"
    )
    messagebox.showinfo("Analisis Big-O", msg)

# ================================================================
# GUI TKINTER
# ================================================================

root = tk.Tk()
root.title("Knapsack DP vs Greedy — Super Extended Version")
root.geometry("1200x900")

title_label = tk.Label(root, text="KNAPSACK OPTIMASI MAKANAN — DP vs Greedy", font=("Arial", 18, "bold"))
title_label.pack(pady=10)

# INPUT FRAME
frame_input = tk.Frame(root)
frame_input.pack(pady=10)

tk.Label(frame_input, text="Masukkan Budget (Rp):", font=("Arial", 12)).grid(row=0, column=0)
entry_budget = tk.Entry(frame_input, width=20)
entry_budget.grid(row=0, column=1)

# OUTPUT
output = scrolledtext.ScrolledText(root, width=140, height=25, font=("Courier", 10))
output.pack(pady=10)

# ================================================================
# FUNGSI TOMBOL
# ================================================================

def run_dp():
    output.delete(1.0, tk.END)

    try:
        W = int(entry_budget.get())
    except:
        messagebox.showerror("Error", "Budget harus berupa angka!")
        return

    dp, best_value, chosen, exec_time = knapsack_dp(W)

    output.insert(tk.END, f"=== 0/1 KNAPSACK — DP ===\n")
    output.insert(tk.END, f"Kapasitas Budget: {rupiah(W)}\n")
    output.insert(tk.END, f"Total Protein Optimal: {best_value:.2f} gram\n")
    output.insert(tk.END, f"Waktu Eksekusi: {exec_time:.6f} detik\n\n")

    output.insert(tk.END, "Makanan Terpilih:\n")
    for c in chosen:
        output.insert(tk.END, f"- {c}\n")

    # simpan DP agar bisa ditampilkan nanti
    root.dp_last = dp

def run_greedy():
    output.delete(1.0, tk.END)

    try:
        W = int(entry_budget.get())
    except:
        messagebox.showerror("Error", "Budget harus berupa angka!")
        return

    total_value, chosen, exec_time = greedy_fractional(W)

    output.insert(tk.END, f"=== GREEDY FRACTIONAL ===\n")
    output.insert(tk.END, f"Kapasitas Budget: {rupiah(W)}\n")
    output.insert(tk.END, f"Total Protein: {total_value:.2f} gram\n")
    output.insert(tk.END, f"Waktu Eksekusi: {exec_time:.6f} detik\n\n")

    output.insert(tk.END, "Makanan Terpilih:\n")
    for name, val, wt, frac in chosen:
        output.insert(tk.END, f"- {name} ({frac*100:.1f}%)\n")

def show_dp():
    try:
        show_dp_table(root.dp_last)
    except:
        messagebox.showerror("Error", "Jalankan DP terlebih dahulu!")

def compare():
    output.delete(1.0, tk.END)

    try:
        W = int(entry_budget.get())
    except:
        messagebox.showerror("Error", "Input angka salah!")
        return

    dp_res = knapsack_dp(W)
    greedy_res = greedy_fractional(W)

    dp_value = dp_res[1]
    dp_time = dp_res[3]

    gr_value = greedy_res[0]
    gr_time = greedy_res[2]

    output.insert(tk.END, "=== PERBANDINGAN DP vs GREEDY ===\n")
    output.insert(tk.END, f"DP Protein    : {dp_value:.2f}\n")
    output.insert(tk.END, f"Greedy Protein: {gr_value:.2f}\n\n")
    output.insert(tk.END, f"DP Time       : {dp_time:.6f} detik\n")
    output.insert(tk.END, f"Greedy Time   : {gr_time:.6f} detik\n\n")

    if dp_value > gr_value:
        output.insert(tk.END, "KESIMPULAN: DP lebih optimal (nilai protein lebih tinggi)\n")
    else:
        output.insert(tk.END, "KESIMPULAN: Greedy menghasilkan protein lebih besar (jarang terjadi)\n")
   
    show_graph(dp_value, gr_value)
    show_time_graph(dp_time, gr_time)

btn1 = tk.Button(root, text="Jalankan DP", width=20, command=run_dp)
btn1.pack(pady=5)

btn2 = tk.Button(root, text="Jalankan Greedy", width=20, command=run_greedy)
btn2.pack(pady=5)

btn3 = tk.Button(root, text="Tampilkan Tabel DP", width=20, command=show_dp)
btn3.pack(pady=5)

btn4 = tk.Button(root, text="Bandingkan Algoritma", width=20, command=compare)
btn4.pack(pady=5)

btn5 = tk.Button(root, text="Lihat Dataset", width=20, command=view_dataset)
btn5.pack(pady=5)

btn6 = tk.Button(root, text="Analisis Big-O", width=20, command=show_big_o)
btn6.pack(pady=5)

root.mainloop()

