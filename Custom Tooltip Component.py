import tkinter as tk


class CustomTooltip:
    def __init__(self, widget, text, bg="#333", fg="#fff"):
        self.widget = widget
        self.text = text
        self.bg = bg
        self.fg = fg
        self.tooltip_window = None
        self.opacity = 0
        self.step = 0.1  # velocidade da animação

        # Eventos de mouse
        self.widget.bind("<Enter>", self.show_tooltip)
        self.widget.bind("<Leave>", self.hide_tooltip)

    def show_tooltip(self, event=None):
        if self.tooltip_window or not self.text:
            return

        # Cria janela do tooltip
        self.tooltip_window = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True)  # sem bordas
        tw.attributes("-topmost", True)
        tw.attributes("-alpha", 0)  # inicia transparente

        label = tk.Label(
            tw,
            text=self.text,
            bg=self.bg,
            fg=self.fg,
            font=("Arial", 11),
            padx=10,
            pady=5,
            wraplength=180,
            relief="solid",
            bd=1,
        )
        label.pack(ipadx=5)

        # Posição relativa ao botão
        x = self.widget.winfo_rootx() + self.widget.winfo_width() // 2 - 90
        y = self.widget.winfo_rooty() - 40
        tw.wm_geometry(f"+{x}+{y}")

        # Animação de fade-in
        self.fade_in()

    def fade_in(self):
        if self.tooltip_window and self.opacity < 1:
            self.opacity += self.step
            self.tooltip_window.attributes("-alpha", self.opacity)
            self.tooltip_window.after(30, self.fade_in)

    def hide_tooltip(self, event=None):
        if self.tooltip_window:
            self.fade_out()

    def fade_out(self):
        if self.tooltip_window and self.opacity > 0:
            self.opacity -= self.step
            self.tooltip_window.attributes("-alpha", self.opacity)
            self.tooltip_window.after(30, self.fade_out)
        else:
            if self.tooltip_window:
                self.tooltip_window.destroy()
                self.tooltip_window = None
                self.opacity = 0


# ---------------------- Interface Principal ---------------------- #
root = tk.Tk()
root.title("Custom Tooltip Example")
root.geometry("400x300")
root.configure(bg="#f4f6f8")

# Botão estilizado como no seu exemplo
btn = tk.Label(
    root,
    text="Hover Me",
    bg="#905b00",
    fg="white",
    font=("Arial", 14, "bold"),
    padx=18,
    pady=12,
    cursor="hand2",
    relief="ridge",
    bd=3
)
btn.pack(pady=100)

# Adiciona o tooltip
CustomTooltip(btn, "This is a custom tooltip with smooth animation!")

root.mainloop()
