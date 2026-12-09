
import tkinter as tk
from tkinter import messagebox


class GoNoGoGauge:
    def __init__(self, root):
        self.root = root
        self.root.title("Go / No-Go Dimension Gauge")
        self.root.geometry("1050x720")
        self.root.minsize(850, 620)
        self.root.configure(bg="#101827")

        self.minimum = tk.StringVar(value="9.80")
        self.maximum = tk.StringVar(value="10.20")
        self.sample = tk.StringVar(value="10.00")

        self.build_ui()

    def build_ui(self):
        title = tk.Label(
            self.root,
            text="GO / NO-GO DIMENSION GAUGE",
            font=("Segoe UI", 23, "bold"),
            bg="#101827",
            fg="#f5b85c"
        )
        title.pack(pady=(22, 5))

        subtitle = tk.Label(
            self.root,
            text="Check whether a measured part is within the permitted tolerance",
            font=("Segoe UI", 10),
            bg="#101827",
            fg="#a9bbd0"
        )
        subtitle.pack(pady=(0, 20))

        body = tk.Frame(self.root, bg="#101827")
        body.pack(fill="both", expand=True, padx=28, pady=10)

        left = tk.Frame(body, bg="#1d2d46", padx=25, pady=22)
        left.pack(side="left", fill="both", expand=True, padx=(0, 12))

        right = tk.Frame(body, bg="#1d2d46", padx=20, pady=22)
        right.pack(side="right", fill="both", expand=True, padx=(12, 0))

        tk.Label(
            left, text="MEASUREMENT SETTINGS",
            font=("Segoe UI", 14, "bold"),
            bg="#1d2d46", fg="#f5b85c"
        ).pack(anchor="w", pady=(0, 20))

        self.add_field(left, "Minimum permitted value (mm)", self.minimum)
        self.add_field(left, "Maximum permitted value (mm)", self.maximum)
        self.add_field(left, "Measured sample value (mm)", self.sample)

        tk.Button(
            left,
            text="CHECK MEASUREMENT",
            command=self.check_measurement,
            font=("Segoe UI", 11, "bold"),
            bg="#16b8c9",
            fg="#102033",
            activebackground="#36d2df",
            relief="flat",
            cursor="hand2",
            pady=12
        ).pack(fill="x", pady=(25, 10))

        tk.Button(
            left,
            text="RESET",
            command=self.reset,
            font=("Segoe UI", 10, "bold"),
            bg="#344966",
            fg="white",
            activebackground="#456181",
            relief="flat",
            cursor="hand2",
            pady=10
        ).pack(fill="x")

        tk.Label(
            left,
            text="HOW IT WORKS",
            font=("Segoe UI", 12, "bold"),
            bg="#1d2d46",
            fg="#f5b85c"
        ).pack(anchor="w", pady=(30, 10))

        instructions = (
            "1. Enter the minimum allowed measurement.\n"
            "2. Enter the maximum allowed measurement.\n"
            "3. Enter the measured sample value.\n"
            "4. Click CHECK MEASUREMENT.\n"
            "5. View the GO or NO-GO result."
        )

        tk.Label(
            left,
            text=instructions,
            justify="left",
            font=("Segoe UI", 10),
            bg="#1d2d46",
            fg="#cbd7e5",
            wraplength=260
        ).pack(anchor="w")

        tk.Label(
            right,
            text="INSPECTION RESULT",
            font=("Segoe UI", 14, "bold"),
            bg="#1d2d46",
            fg="#f5b85c"
        ).pack(pady=(5, 30))

        self.result_label = tk.Label(
            right,
            text="READY",
            font=("Segoe UI", 30, "bold"),
            bg="#344966",
            fg="white",
            width=14,
            pady=25
        )
        self.result_label.pack(pady=10)

        self.status_label = tk.Label(
            right,
            text="Enter measurements to begin inspection.",
            font=("Segoe UI", 11),
            bg="#1d2d46",
            fg="#cbd7e5",
            wraplength=350
        )
        self.status_label.pack(pady=15)

        tk.Label(
            right,
            text="TOLERANCE RANGE",
            font=("Segoe UI", 12, "bold"),
            bg="#1d2d46",
            fg="#f5b85c"
        ).pack(pady=(25, 12))

        self.range_label = tk.Label(
            right,
            text="Minimum: 9.80 mm\nMaximum: 10.20 mm",
            font=("Segoe UI", 12),
            bg="#253b59",
            fg="white",
            justify="center",
            pady=18
        )
        self.range_label.pack(fill="x")

        self.gauge_canvas = tk.Canvas(
            right,
            height=100,
            bg="#1d2d46",
            highlightthickness=0
        )
        self.gauge_canvas.pack(fill="x", pady=20)

        self.draw_gauge(0.5)

        self.detail_label = tk.Label(
            right,
            text="No measurement checked yet.",
            font=("Segoe UI", 10),
            bg="#1d2d46",
            fg="#a9bbd0",
            wraplength=350
        )
        self.detail_label.pack(pady=5)

        footer = tk.Label(
            self.root,
            text="Educational measurement simulator | Not a certified inspection instrument",
            font=("Segoe UI", 9),
            bg="#101827",
            fg="#8294aa"
        )
        footer.pack(pady=12)

    def add_field(self, parent, label_text, variable):
        tk.Label(
            parent,
            text=label_text,
            font=("Segoe UI", 10, "bold"),
            bg="#1d2d46",
            fg="#dce7f3"
        ).pack(anchor="w", pady=(8, 5))

        entry = tk.Entry(
            parent,
            textvariable=variable,
            font=("Segoe UI", 12),
            bg="#f3f6fa",
            fg="#172438",
            relief="flat"
        )
        entry.pack(fill="x", ipady=9)

    def draw_gauge(self, position, color="#16b8c9"):
        self.gauge_canvas.delete("all")

        width = max(self.gauge_canvas.winfo_width(), 300)
        start = 20
        end = width - 20
        center = start + (end - start) * position

        self.gauge_canvas.create_rectangle(
            start, 35, end, 58,
            fill="#344966", outline=""
        )

        self.gauge_canvas.create_rectangle(
            start, 35, center, 58,
            fill=color, outline=""
        )

        self.gauge_canvas.create_oval(
            center - 9, 28, center + 9, 65,
            fill=color, outline="white", width=2
        )

        self.gauge_canvas.create_text(
            start, 80, text="LOW",
            fill="#a9bbd0", anchor="w"
        )

        self.gauge_canvas.create_text(
            end, 80, text="HIGH",
            fill="#a9bbd0", anchor="e"
        )

    def check_measurement(self):
        try:
            minimum = float(self.minimum.get())
            maximum = float(self.maximum.get())
            sample = float(self.sample.get())

            if minimum >= maximum:
                messagebox.showerror(
                    "Invalid tolerance",
                    "Maximum must be greater than minimum."
                )
                return

            if minimum < 0 or maximum < 0 or sample < 0:
                messagebox.showerror(
                    "Invalid measurement",
                    "Please enter non-negative values."
                )
                return

        except ValueError:
            messagebox.showerror(
                "Invalid input",
                "Please enter valid numeric measurements."
            )
            return

        self.range_label.config(
            text=f"Minimum: {minimum:.2f} mm\nMaximum: {maximum:.2f} mm"
        )

        position = (sample - minimum) / (maximum - minimum)
        position = max(0, min(1, position))

        self.draw_gauge(position)

        if minimum <= sample <= maximum:
            self.result_label.config(
                text="GO",
                bg="#147d58",
                fg="white"
            )
            self.status_label.config(
                text="PASS: The measured value is within the permitted tolerance.",
                fg="#63e6a8"
            )
            self.detail_label.config(
                text=f"Measured value: {sample:.2f} mm\n"
                     f"Allowed range: {minimum:.2f}–{maximum:.2f} mm"
            )
        else:
            self.result_label.config(
                text="NO-GO",
                bg="#b43e4b",
                fg="white"
            )
            if sample < minimum:
                difference = minimum - sample
                reason = f"Below minimum by {difference:.2f} mm."
            else:
                difference = sample - maximum
                reason = f"Above maximum by {difference:.2f} mm."

            self.status_label.config(
                text="FAIL: The measured value is outside the permitted tolerance.",
                fg="#ff8791"
            )
            self.detail_label.config(
                text=f"Measured value: {sample:.2f} mm\n{reason}"
            )

    def reset(self):
        self.minimum.set("9.80")
        self.maximum.set("10.20")
        self.sample.set("10.00")

        self.result_label.config(
            text="READY",
            bg="#344966",
            fg="white"
        )
        self.status_label.config(
            text="Enter measurements to begin inspection.",
            fg="#cbd7e5"
        )
        self.range_label.config(
            text="Minimum: 9.80 mm\nMaximum: 10.20 mm"
        )
        self.detail_label.config(
            text="No measurement checked yet."
        )
        self.draw_gauge(0.5)


if __name__ == "__main__":
    root = tk.Tk()
    app = GoNoGoGauge(root)
    root.mainloop()
