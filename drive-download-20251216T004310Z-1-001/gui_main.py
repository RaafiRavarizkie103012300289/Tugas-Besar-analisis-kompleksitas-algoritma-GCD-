import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from gcd_iterative import GCDIterative
from gcd_recursive import GCDRecursive
from analyzer import AlgorithmAnalyzer
import numpy as np


class GCDAnalyzerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Analisis Kompleksitas Algoritma GCD - Euclidean")
        self.root.geometry("1280x720")
        self.root.configure(bg="#f5f5f5")

        self.iterative_algo = GCDIterative()
        self.recursive_algo = GCDRecursive()
        self.analyzer = AlgorithmAnalyzer()

        self.setup_ui()

    def setup_ui(self):
        main_container = tk.Frame(self.root, bg="#f5f5f5")
        main_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        header = tk.Label(
            main_container,
            text="Analisis Kompleksitas Algoritma GCD - Euclidean",
            font=("Arial", 18, "bold"),
            bg="#f5f5f5",
            fg="#1565C0"
        )
        header.pack(pady=(0, 15))

        calc_container = tk.Frame(main_container, bg="#f5f5f5")
        calc_container.pack(fill=tk.X, pady=(0, 15))

        iter_panel = self.algorithm_panel(calc_container, "Algoritma Iteratif", "iterative")
        iter_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        rec_panel = self.algorithm_panel(calc_container, "Algoritma Rekursif", "recursive")
        rec_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0))

        middle_container = tk.Frame(main_container, bg="#f5f5f5")
        middle_container.pack(fill=tk.BOTH, expand=True)

        self.setup_analysis_section(middle_container)

        self.setup_example_section(middle_container)

    def algorithm_panel(self, parent, title, algo_type):
        panel = tk.LabelFrame(
            parent, text=title, bg="white",
            font=("Arial", 11, "bold"),
            padx=15, pady=15
        )

        input_frame = tk.LabelFrame(panel, text="Input", bg="white", padx=15, pady=10)
        input_frame.pack(fill=tk.X, pady=(0, 10))

        tk.Label(input_frame, text="Nilai A:", bg="white", font=("Arial", 10)).grid(
            row=0, column=0, sticky="w", pady=5
        )
        entry_a = tk.Entry(input_frame, width=12, font=("Arial", 10))
        entry_a.grid(row=0, column=1, padx=10, pady=5)
        entry_a.insert(0, "48")

        tk.Label(input_frame, text="Nilai B:", bg="white", font=("Arial", 10)).grid(
            row=1, column=0, sticky="w", pady=5
        )
        entry_b = tk.Entry(input_frame, width=12, font=("Arial", 10))
        entry_b.grid(row=1, column=1, padx=10, pady=5)
        entry_b.insert(0, "18")

        btn = tk.Button(
            input_frame,
            text="Hitung",
            command=lambda: self.calculate_single(algo_type, entry_a, entry_b),
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            relief=tk.RAISED,
            bd=2,
            padx=20,
            pady=5,
            cursor="hand2"
        )
        btn.grid(row=2, column=0, columnspan=2, pady=10)

        result_frame = tk.LabelFrame(panel, text="Hasil", bg="white", padx=10, pady=10)
        result_frame.pack(fill=tk.BOTH, expand=True)

        result_text = tk.Text(
            result_frame,
            height=10,
            font=("Courier New", 9),
            wrap=tk.WORD,
            bg="#f9f9f9",
            relief=tk.FLAT,
            padx=8,
            pady=8
        )
        result_text.pack(fill=tk.BOTH, expand=True)
        result_text.insert("1.0", "Belum ada hasil.\nKlik Hitung untuk memulai.")
        result_text.config(state="disabled")

        if algo_type == "iterative":
            self.iter_result_text = result_text
            self.iter_entry_a = entry_a
            self.iter_entry_b = entry_b
        else:
            self.rec_result_text = result_text
            self.rec_entry_a = entry_a
            self.rec_entry_b = entry_b

        return panel

    def calculate_single(self, algo_type, entry_a, entry_b):
        try:
            a = int(entry_a.get())
            b = int(entry_b.get())

            if a <= 0 or b <= 0:
                raise ValueError("Nilai harus positif!")

            if algo_type == "iterative":
                algo = self.iterative_algo
                result_box = self.iter_result_text
                name = "ITERATIF"
            else:
                algo = self.recursive_algo
                result_box = self.rec_result_text
                name = "REKURSIF"

            result = algo.calculate(a, b)
            ops = algo.get_operation_count()
            time_exec = algo.measure_execution_time(a, b, 10000)

            text = (
                f"{'='*35}\n"
                f"  {name}\n"
                f"{'='*35}\n\n"
                f"Input: A={a}, B={b}\n"
                f"Hasil: GCD = {result}\n\n"
                f"Operasi  : {ops} kali\n"
                f"Waktu    : {time_exec*1e6:.4f} μs\n"
                f"           ({time_exec*1e9:.2f} ns)\n\n"
                f"Time     : O(log n)\n"
                f"Space    : O({'1' if algo_type == 'iterative' else 'log n'})\n\n"
                f"n = max({a},{b}) = {max(a, b)}\n"
                f"log₂({max(a, b)}) ≈ {np.log2(max(a, b)):.2f}\n"
            )

            result_box.config(state="normal")
            result_box.delete("1.0", tk.END)
            result_box.insert("1.0", text)
            result_box.config(state="disabled")

        except ValueError as e:
            messagebox.showerror("Error", f"Input tidak valid!\n{str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan:\n{str(e)}")

    def setup_analysis_section(self, parent):
        analysis_container = tk.Frame(parent, bg="#f5f5f5")
        analysis_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        analysis_panel = tk.LabelFrame(
            analysis_container,
            text="Analisis Perbandingan",
            bg="white",
            font=("Arial", 11, "bold"),
            padx=15,
            pady=15
        )
        analysis_panel.pack(fill=tk.BOTH, expand=True)

        control_frame = tk.Frame(analysis_panel, bg="white")
        control_frame.pack(fill=tk.X, pady=(0, 10))

        left_control = tk.Frame(control_frame, bg="white")
        left_control.pack(side=tk.LEFT)

        tk.Label(
            left_control,
            text="Ukuran Dataset:",
            bg="white",
            font=("Arial", 10, "bold")
        ).pack(anchor="w", pady=(0, 5))

        self.size_var = tk.StringVar(value="auto")
        sizes = [
            ("Auto", "auto"),
            ("Kecil", "small"),
            ("Sedang", "medium"),
            ("Besar", "large")
        ]

        for txt, val in sizes:
            tk.Radiobutton(
                left_control,
                text=txt,
                variable=self.size_var,
                value=val,
                bg="white",
                font=("Arial", 9)
            ).pack(anchor="w", pady=2)

        right_control = tk.Frame(control_frame, bg="white")
        right_control.pack(side=tk.LEFT, padx=(30, 0))

        tk.Button(
            right_control,
            text="Mulai Analisis",
            command=self.run_comparison_analysis,
            bg="#2196F3",
            fg="white",
            font=("Arial", 10, "bold"),
            relief=tk.RAISED,
            bd=3,
            padx=25,
            pady=8,
            cursor="hand2"
        ).pack(pady=(10, 10))

        self.progress = ttk.Progressbar(right_control, length=200, mode='determinate')
        self.progress.pack(pady=5)

        self.progress_label = tk.Label(
            right_control,
            text="Siap",
            bg="white",
            font=("Arial", 9),
            fg="#666"
        )
        self.progress_label.pack(pady=5)

        graph_container = tk.Frame(analysis_panel, bg="white")
        graph_container.pack(fill=tk.BOTH, expand=True)

        self.figure, (self.ax1, self.ax2) = plt.subplots(1, 2, figsize=(11, 4))
        self.figure.patch.set_facecolor('white')
        
        self.canvas = FigureCanvasTkAgg(self.figure, graph_container)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        toolbar = NavigationToolbar2Tk(self.canvas, graph_container)
        toolbar.update()

        self.ax1.set_title("Waktu Eksekusi", fontsize=11, fontweight='bold')
        self.ax1.set_xlabel("Ukuran Input (n)", fontsize=9)
        self.ax1.set_ylabel("Waktu (μs)", fontsize=9)
        self.ax1.grid(True, alpha=0.3, linestyle='--')

        self.ax2.set_title("Jumlah Operasi", fontsize=11, fontweight='bold')
        self.ax2.set_xlabel("Ukuran Input (n)", fontsize=9)
        self.ax2.set_ylabel("Operasi", fontsize=9)
        self.ax2.grid(True, alpha=0.3, linestyle='--')

        self.figure.tight_layout()
        self.canvas.draw()

    def setup_example_section(self, parent):
        example_container = tk.Frame(parent, bg="#f5f5f5")
        example_container.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))

        example_panel = tk.LabelFrame(
            example_container,
            text="Contoh Kasus Nyata",
            bg="white",
            font=("Arial", 11, "bold"),
            padx=15,
            pady=15
        )
        example_panel.pack(fill=tk.BOTH, expand=True)

        example = self.analyzer.get_example_case()

        tk.Label(
            example_panel,
            text=example['title'],
            bg="white",
            font=("Arial", 11, "bold"),
            fg="#1565C0"
        ).pack(anchor="w", pady=(0, 10))

        tk.Label(
            example_panel,
            text=f"📌 {example['desc']}",
            bg="white",
            font=("Arial", 9),
            wraplength=280,
            justify="left"
        ).pack(anchor="w", pady=(0, 15))

        tk.Label(
            example_panel,
            text=f"Input:\nA = {example['a']}\nB = {example['b']}",
            bg="white",
            font=("Arial", 10, "bold"),
            fg="#2E7D32",
            justify="left"
        ).pack(anchor="w", pady=(0, 15))

        tk.Button(
            example_panel,
            text="Hitung Contoh Ini",
            command=lambda: self.load_example(example),
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            relief=tk.RAISED,
            bd=2,
            padx=20,
            pady=8,
            cursor="hand2"
        ).pack(pady=(0, 15))

        self.solution_label = tk.Label(
            example_panel,
            text="",
            bg="white",
            font=("Arial", 9),
            wraplength=280,
            justify="left",
            fg="#D32F2F"
        )
        self.solution_label.pack(anchor="w", pady=(0, 15))

        self.explanation_label = tk.Label(
            example_panel,
            text="",
            bg="white",
            font=("Arial", 8, "italic"),
            wraplength=280,
            justify="left",
            fg="#555"
        )
        self.explanation_label.pack(anchor="w")
        
        self.current_example = example

    def load_example(self, example):
        self.iter_entry_a.delete(0, tk.END)
        self.iter_entry_a.insert(0, str(example['a']))
        self.iter_entry_b.delete(0, tk.END)
        self.iter_entry_b.insert(0, str(example['b']))
        
        self.rec_entry_a.delete(0, tk.END)
        self.rec_entry_a.insert(0, str(example['a']))
        self.rec_entry_b.delete(0, tk.END)
        self.rec_entry_b.insert(0, str(example['b']))
        
        self.solution_label.config(text=f"Solusi:\n{example['solution']}")
        self.explanation_label.config(text=f"{example['explanation']}")
        
        self.calculate_single("iterative", self.iter_entry_a, self.iter_entry_b)
        self.calculate_single("recursive", self.rec_entry_a, self.rec_entry_b)

    def run_comparison_analysis(self):
        self.progress["value"] = 0
        self.progress_label.config(text="Menganalisis...", fg="#FF9800")
        self.root.update()

        cases = self.generate_test_cases(self.size_var.get())
        results = self.analyzer.run_comparison(cases, self.update_progress)
        self.plot_results(results)

        self.progress_label.config(text="Selesai!", fg="#4CAF50")

    def plot_results(self, results):
        self.ax1.clear()
        self.ax2.clear()

        self.ax1.plot(
            results["sizes"], results["iterative_times"],
            marker='o', label="Iteratif", linewidth=2,
            markersize=7, color='#2196F3'
        )
        self.ax1.plot(
            results["sizes"], results["recursive_times"],
            marker='s', label="Rekursif", linewidth=2,
            markersize=7, color='#FF5722'
        )
        self.ax1.set_title("Waktu Eksekusi", fontsize=11, fontweight='bold')
        self.ax1.set_xlabel("Ukuran Input (n)", fontsize=9)
        self.ax1.set_ylabel("Waktu (μs)", fontsize=9)
        self.ax1.grid(True, alpha=0.3, linestyle='--')
        self.ax1.legend(fontsize=9, loc='best')

        self.ax2.plot(
            results["sizes"], results["iterative_operations"],
            marker='o', label="Iteratif", linewidth=2,
            markersize=7, color='#4CAF50'
        )
        self.ax2.plot(
            results["sizes"], results["recursive_operations"],
            marker='s', label="Rekursif", linewidth=2,
            markersize=7, color='#FF9800'
        )
        self.ax2.set_title("Jumlah Operasi", fontsize=11, fontweight='bold')
        self.ax2.set_xlabel("Ukuran Input (n)", fontsize=9)
        self.ax2.set_ylabel("Operasi", fontsize=9)
        self.ax2.grid(True, alpha=0.3, linestyle='--')
        self.ax2.legend(fontsize=9, loc='best')

        self.figure.tight_layout()
        self.canvas.draw()

    def update_progress(self, val):
        self.progress["value"] = val
        self.root.update_idletasks()

    def generate_test_cases(self, size):
        if size == "small":
            sizes = [10, 25, 50, 75, 100]
        elif size == "medium":
            sizes = [100, 250, 500, 750, 1000]
        elif size == "large":
            sizes = [1000, 2500, 5000, 7500, 10000]
        else:  # auto
            sizes = [10, 50, 100, 250, 500, 750, 1000]

        return [(n, int(n * 0.618)) for n in sizes]


def main():
    root = tk.Tk()
    app = GCDAnalyzerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()