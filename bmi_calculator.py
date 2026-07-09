import tkinter as tk
from tkinter import ttk, messagebox

# ---------- 색상 팔레트 (밝고 모던한 톤) ----------
BG_COLOR = "#F5F7FB"
CARD_COLOR = "#FFFFFF"
PRIMARY_COLOR = "#4F6EF7"
PRIMARY_HOVER = "#3D5AE0"
TEXT_COLOR = "#1F2333"
SUB_TEXT_COLOR = "#8A8FA3"
ENTRY_BG = "#F0F2F8"

CATEGORY_STYLE = {
    "저체중": {"color": "#4F6EF7", "bg": "#EAF0FF"},
    "정상": {"color": "#22B573", "bg": "#E6F8EF"},
    "과체중": {"color": "#F5A623", "bg": "#FFF3DF"},
    "비만": {"color": "#F16A3F", "bg": "#FFE9E0"},
    "고도비만": {"color": "#E0304F", "bg": "#FDE3E7"},
}


def classify_bmi(bmi: float) -> str:
    if bmi < 18.5:
        return "저체중"
    elif bmi < 23:
        return "정상"
    elif bmi < 25:
        return "과체중"
    elif bmi < 30:
        return "비만"
    else:
        return "고도비만"


class BMIApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BMI 계산기")
        self.geometry("420x620")
        self.resizable(False, False)
        self.configure(bg=BG_COLOR)

        self._build_style()
        self._build_layout()

    def _build_style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(
            "TButton",
            background=PRIMARY_COLOR,
            foreground="white",
            font=("Helvetica", 13, "bold"),
            padding=12,
            borderwidth=0,
        )
        style.map(
            "TButton",
            background=[("active", PRIMARY_HOVER)],
        )

    def _build_layout(self):
        # 헤더
        header = tk.Label(
            self,
            text="BMI 계산기",
            font=("Helvetica", 24, "bold"),
            bg=BG_COLOR,
            fg=TEXT_COLOR,
        )
        header.pack(pady=(36, 4))

        subheader = tk.Label(
            self,
            text="키와 몸무게를 입력하면 체질량지수를 계산해드려요",
            font=("Helvetica", 11),
            bg=BG_COLOR,
            fg=SUB_TEXT_COLOR,
        )
        subheader.pack(pady=(0, 24))

        # 입력 카드
        card = tk.Frame(self, bg=CARD_COLOR, highlightthickness=0)
        card.pack(padx=28, pady=(0, 20), fill="x")
        card.pack_propagate(True)

        inner = tk.Frame(card, bg=CARD_COLOR)
        inner.pack(padx=24, pady=24, fill="x")

        self.height_entry = self._add_input_field(inner, "키 (cm)", "예: 170")
        self.weight_entry = self._add_input_field(inner, "몸무게 (kg)", "예: 65")

        calc_btn = ttk.Button(
            self, text="BMI 계산하기", command=self.calculate, style="TButton"
        )
        calc_btn.pack(padx=28, pady=(4, 24), fill="x")

        # 결과 카드
        self.result_card = tk.Frame(self, bg=CARD_COLOR)
        self.result_card.pack(padx=28, pady=(0, 20), fill="x")

        result_inner = tk.Frame(self.result_card, bg=CARD_COLOR)
        result_inner.pack(padx=24, pady=24, fill="x")

        tk.Label(
            result_inner,
            text="나의 BMI",
            font=("Helvetica", 11),
            bg=CARD_COLOR,
            fg=SUB_TEXT_COLOR,
        ).pack(anchor="w")

        self.bmi_value_label = tk.Label(
            result_inner,
            text="--",
            font=("Helvetica", 40, "bold"),
            bg=CARD_COLOR,
            fg=TEXT_COLOR,
        )
        self.bmi_value_label.pack(anchor="w", pady=(4, 12))

        self.badge = tk.Label(
            result_inner,
            text="키와 몸무게를 입력해주세요",
            font=("Helvetica", 13, "bold"),
            bg=ENTRY_BG,
            fg=SUB_TEXT_COLOR,
            padx=16,
            pady=8,
        )
        self.badge.pack(anchor="w")

        # 하단 분류표
        self._build_scale_legend()

        self.bind("<Return>", lambda event: self.calculate())

    def _add_input_field(self, parent, label_text, placeholder):
        tk.Label(
            parent,
            text=label_text,
            font=("Helvetica", 11, "bold"),
            bg=CARD_COLOR,
            fg=TEXT_COLOR,
        ).pack(anchor="w", pady=(0, 6))

        entry = tk.Entry(
            parent,
            font=("Helvetica", 14),
            bg=ENTRY_BG,
            fg=TEXT_COLOR,
            relief="flat",
            insertbackground=TEXT_COLOR,
        )
        entry.pack(fill="x", ipady=8, pady=(0, 16))
        entry.insert(0, "")
        entry.config(highlightbackground=ENTRY_BG, highlightcolor=PRIMARY_COLOR, highlightthickness=1)

        placeholder_color = SUB_TEXT_COLOR

        def on_focus_in(_):
            if entry.get() == placeholder:
                entry.delete(0, tk.END)
                entry.config(fg=TEXT_COLOR)

        def on_focus_out(_):
            if not entry.get():
                entry.insert(0, placeholder)
                entry.config(fg=placeholder_color)

        entry.insert(0, placeholder)
        entry.config(fg=placeholder_color)
        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)
        entry.placeholder = placeholder
        return entry

    def _build_scale_legend(self):
        legend = tk.Frame(self, bg=BG_COLOR)
        legend.pack(padx=28, pady=(0, 20), fill="x")

        ranges = [
            ("저체중", "18.5 미만"),
            ("정상", "18.5 ~ 22.9"),
            ("과체중", "23 ~ 24.9"),
            ("비만", "25 ~ 29.9"),
            ("고도비만", "30 이상"),
        ]

        for name, range_text in ranges:
            row = tk.Frame(legend, bg=BG_COLOR)
            row.pack(fill="x", pady=2)

            dot = tk.Label(
                row, text="●", font=("Helvetica", 10),
                fg=CATEGORY_STYLE[name]["color"], bg=BG_COLOR
            )
            dot.pack(side="left", padx=(0, 8))

            tk.Label(
                row, text=name, font=("Helvetica", 10, "bold"),
                fg=TEXT_COLOR, bg=BG_COLOR, width=8, anchor="w"
            ).pack(side="left")

            tk.Label(
                row, text=range_text, font=("Helvetica", 10),
                fg=SUB_TEXT_COLOR, bg=BG_COLOR
            ).pack(side="left")

    def _get_value(self, entry):
        text = entry.get().strip()
        if text == entry.placeholder:
            return None
        return text

    def calculate(self):
        height_text = self._get_value(self.height_entry)
        weight_text = self._get_value(self.weight_entry)

        if not height_text or not weight_text:
            messagebox.showwarning("입력 필요", "키와 몸무게를 모두 입력해주세요.")
            return

        try:
            height_cm = float(height_text)
            weight_kg = float(weight_text)
        except ValueError:
            messagebox.showerror("입력 오류", "키와 몸무게는 숫자로 입력해주세요.")
            return

        if height_cm <= 0 or weight_kg <= 0:
            messagebox.showerror("입력 오류", "키와 몸무게는 0보다 큰 값이어야 해요.")
            return

        height_m = height_cm / 100
        bmi = weight_kg / (height_m ** 2)
        category = classify_bmi(bmi)
        style = CATEGORY_STYLE[category]

        self.bmi_value_label.config(text=f"{bmi:.1f}")
        self.badge.config(
            text=f"{category}",
            bg=style["bg"],
            fg=style["color"],
        )


if __name__ == "__main__":
    app = BMIApp()
    app.mainloop()
