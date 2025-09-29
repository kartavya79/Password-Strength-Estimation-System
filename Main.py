import tkinter as tk
from tkinter import font
import string
import random
import threading
import time


class ModernPasswordAnalyzer:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🔐 Password Analyzer")
        self.root.geometry("550x700")
        self.root.resizable(True, True)

        # Color scheme
        self.colors = {
            'bg_gradient_start': '#667eea',
            'bg_gradient_end': '#764ba2',
            'card_bg': '#ffffff',
            'card_shadow': '#e5e7eb',
            'primary': '#667eea',
            'weak': '#ef4444',
            'moderate': '#f59e0b',
            'strong': '#10b981',
            'very_strong': '#059669',
            'text_primary': '#1f2937',
            'text_secondary': '#6b7280',
            'input_bg': '#ffffff',
            'input_border': '#e5e7eb',
            'input_focus': '#667eea'
        }

        self.root.configure(bg=self.colors['bg_gradient_start'])

        self.setup_fonts()
        self.create_gradient_background()
        self.create_main_container()
        self.create_widgets()

        self.animation_running = False
        self.center_window()

    def setup_fonts(self):
        self.fonts = {
            'heading': font.Font(family="Segoe UI", size=24, weight="bold"),
            'subheading': font.Font(family="Segoe UI", size=14, weight="bold"),
            'body': font.Font(family="Segoe UI", size=11),
            'button': font.Font(family="Segoe UI", size=12, weight="bold"),
            'monospace': font.Font(family="Consolas", size=10, weight="bold")
        }

    def center_window(self):
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def create_gradient_background(self):
        """Paints a vertical gradient background"""
        self.canvas = tk.Canvas(self.root, highlightthickness=0, bd=0)
        self.canvas.place(x=0, y=0, relwidth=1, relheight=1)

        width, height = 550, 700
        steps = 100

        r1, g1, b1 = 0x66, 0x7e, 0xea  # start color
        r2, g2, b2 = 0x76, 0x4b, 0xa2  # end color

        for i in range(steps):
            ratio = i / (steps - 1)
            r = int(r1 + (r2 - r1) * ratio)
            g = int(g1 + (g2 - g1) * ratio)
            b = int(b1 + (b2 - b1) * ratio)
            color = f"#{r:02x}{g:02x}{b:02x}"

            y_start = int(i * height / steps)
            y_end = int((i + 1) * height / steps)
            self.canvas.create_rectangle(0, y_start, width, y_end, fill=color, outline=color)

        # Put gradient behind everything else
        self.canvas.lower("all")

    def create_main_container(self):
        shadow_frame = tk.Frame(self.root, bg='#cccccc', bd=0)
        shadow_frame.place(relx=0.5, rely=0.5, anchor='center', width=485, height=645)

        self.main_frame = tk.Frame(self.root, bg=self.colors['card_bg'], bd=0, relief='raised')
        self.main_frame.place(relx=0.5, rely=0.5, anchor='center', width=480, height=640)

    def create_widgets(self):
        self.title_label = tk.Label(
            self.main_frame,
            text="🔐 Password Analyzer",
            font=self.fonts['heading'],
            fg=self.colors['primary'],
            bg=self.colors['card_bg']
        )
        self.title_label.pack(pady=(40, 30))

        self.create_input_section()
        self.create_analyze_button()

        self.results_frame = tk.Frame(self.main_frame, bg=self.colors['card_bg'])
        self.results_frame.pack(fill='both', expand=True, padx=30, pady=(20, 30))
        self.results_frame.pack_forget()

    def create_input_section(self):
        input_container = tk.Frame(self.main_frame, bg=self.colors['card_bg'])
        input_container.pack(fill='x', padx=30, pady=(0, 20))

        self.password_var = tk.StringVar()
        self.password_entry = tk.Entry(
            input_container,
            textvariable=self.password_var,
            font=self.fonts['body'],
            bg=self.colors['input_bg'],
            fg=self.colors['text_primary'],
            bd=2,
            relief='solid',
            highlightthickness=2,
            highlightcolor=self.colors['input_focus'],
            highlightbackground=self.colors['input_border'],
            show=''
        )
        self.password_entry.pack(fill='x', ipady=12, ipadx=15)

        self.password_entry.insert(0, "Enter your password...")
        self.password_entry.configure(fg=self.colors['text_secondary'], show='')

        self.password_entry.bind('<FocusIn>', self.on_entry_focus_in)
        self.password_entry.bind('<FocusOut>', self.on_entry_focus_out)
        self.password_entry.bind('<Return>', lambda e: self.analyze_password())
        self.password_entry.bind('<KeyPress>', self.on_key_press)

        self.show_password = False
        toggle_frame = tk.Frame(input_container, bg=self.colors['card_bg'])
        toggle_frame.pack(fill='x', pady=(5, 0))

        self.toggle_btn = tk.Button(
            toggle_frame,
            text="👁️ Show",
            font=self.fonts['body'],
            bg=self.colors['card_bg'],
            fg=self.colors['text_secondary'],
            bd=0,
            cursor='hand2',
            command=self.toggle_password_visibility
        )
        self.toggle_btn.pack(anchor='e')

    def create_analyze_button(self):
        button_frame = tk.Frame(self.main_frame, bg=self.colors['card_bg'])
        button_frame.pack(fill='x', padx=30, pady=(0, 20))

        self.analyze_btn = tk.Button(
            button_frame,
            text="ANALYZE PASSWORD",
            font=self.fonts['button'],
            bg=self.colors['primary'],
            fg='white',
            bd=0,
            relief='flat',
            cursor='hand2',
            command=self.analyze_password,
            pady=15
        )
        self.analyze_btn.pack(fill='x')

    def on_entry_focus_in(self, event):
        if self.password_var.get() == "Enter your password...":
            self.password_entry.delete(0, tk.END)
            self.password_entry.configure(fg=self.colors['text_primary'], show='*')

    def on_entry_focus_out(self, event):
        if not self.password_var.get():
            self.password_entry.insert(0, "Enter your password...")
            self.password_entry.configure(fg=self.colors['text_secondary'], show='')

    def on_key_press(self, event):
        if self.password_var.get() == "Enter your password...":
            self.password_entry.delete(0, tk.END)
            self.password_entry.configure(fg=self.colors['text_primary'], show='*')

    def toggle_password_visibility(self):
        self.show_password = not self.show_password
        if self.password_var.get() != "Enter your password...":
            if self.show_password:
                self.password_entry.configure(show='')
                self.toggle_btn.configure(text="🙈 Hide")
            else:
                self.password_entry.configure(show='*')
                self.toggle_btn.configure(text="👁️ Show")

    def analyze_password(self):
        password = self.password_var.get()
        if password == "Enter your password..." or not password.strip():
            self.show_error("Please enter a valid password!")
            return

        self.show_loading()
        threading.Thread(target=self.perform_analysis, args=(password,), daemon=True).start()

    def show_loading(self):
        self.analyze_btn.configure(text="ANALYZING...", state='disabled')

    def perform_analysis(self, password):
        time.sleep(1)
        result = self.password_analysis(password)
        self.root.after(0, self.display_results, result)

    def password_analysis(self, passwd):
        upper = list(string.ascii_uppercase)
        lower = list(string.ascii_lowercase)
        symbols = list("!@#$%^&*()_+-={}[]|;:'\"/?.>,<")
        num = list("1234567890")

        if not passwd.strip():
            return "Invalid", ["Enter a valid password."], 0, ""

        suggest = []
        score = 0
        has_upper = has_lower = has_digit = has_symbol = False

        if len(passwd) < 7:
            suggest.append("Password is too short! Increase the password length.")
        elif len(passwd) < 10:
            score += 1
            suggest.append("Consider using 10 or more characters.")
        elif len(passwd) < 14:
            score += 2
        else:
            score += 3

        for ch in passwd:
            if ch.isupper():
                has_upper = True
            elif ch.islower():
                has_lower = True
            elif ch.isdigit():
                has_digit = True
            else:
                has_symbol = True

        if has_upper:
            score += 2
        else:
            suggest.append("Add at least one uppercase letter.")

        if has_lower:
            score += 2
        else:
            suggest.append("Add at least one lowercase letter.")

        if has_digit:
            score += 2
        else:
            suggest.append("Add some digits.")

        if has_symbol:
            score += 3
        else:
            suggest.append("Include special characters like !,@,# for more strength.")

        score = min(score, 10)

        if score <= 3:
            rating = "Weak"
        elif score <= 6:
            rating = "Moderate"
        elif score <= 8:
            rating = "Strong"
        else:
            rating = "Very Strong"

        fixed_passwd = passwd
        if rating in ["Weak", "Moderate"]:
            if not has_upper:
                fixed_passwd += random.choice(upper)
            if not has_lower:
                fixed_passwd += random.choice(lower)
            if not has_digit:
                fixed_passwd += random.choice(num)
            if not has_symbol:
                fixed_passwd += random.choice(symbols)
            while len(fixed_passwd) < 14:
                fixed_passwd += random.choice(upper + lower + num + symbols)

        return rating, suggest, score, fixed_passwd

    def display_results(self, result):
        rating, suggestions, score, fixed_password = result

        self.analyze_btn.configure(text="ANALYZE PASSWORD", state='normal')

        for widget in self.results_frame.winfo_children():
            widget.destroy()

        self.results_frame.pack(fill='both', expand=True, padx=30, pady=(20, 30))

        # Just show plain results for stability (can re-add fancy cards later)
        label = tk.Label(
            self.results_frame,
            text=f"Password Strength: {rating}\nScore: {score}/10",
            font=self.fonts['subheading'],
            fg=self.colors['text_primary'],
            bg=self.colors['card_bg']
        )
        label.pack(pady=10)

        if rating in ["Weak", "Moderate"]:
            tk.Label(
                self.results_frame,
                text=f"Suggested Password: {fixed_password}",
                font=self.fonts['monospace'],
                fg=self.colors['text_primary'],
                bg=self.colors['card_bg']
            ).pack(pady=5)

        if suggestions:
            tk.Label(
                self.results_frame,
                text="Suggestions:\n" + "\n".join(["• " + s for s in suggestions]),
                font=self.fonts['body'],
                fg=self.colors['text_secondary'],
                bg=self.colors['card_bg'],
                justify="left"
            ).pack(pady=5)

    def show_error(self, message):
        error_window = tk.Toplevel(self.root)
        error_window.title("Error")
        error_window.geometry("350x120")
        error_window.resizable(False, False)
        error_window.configure(bg=self.colors['weak'])

        label = tk.Label(
            error_window,
            text=message,
            font=self.fonts['body'],
            fg='white',
            bg=self.colors['weak']
        )
        label.pack(expand=True, pady=20)

        ok_btn = tk.Button(
            error_window,
            text="OK",
            font=self.fonts['body'],
            bg='white',
            fg=self.colors['weak'],
            bd=0,
            cursor='hand2',
            command=error_window.destroy,
            padx=20
        )
        ok_btn.pack(pady=(0, 20))

    def run(self):
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()

    def on_closing(self):
        self.root.destroy()


if __name__ == "__main__":
    app = ModernPasswordAnalyzer()
    app.run()
