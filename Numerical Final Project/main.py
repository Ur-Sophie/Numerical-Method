import customtkinter as ctk
from tkinter import ttk, messagebox

import numpy as np
import sympy as sp

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from root_methods import RootMethods
from matrix_methods import MatrixMethods

#theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

BG = "#2D0B3F"
CARD = "#4A154B"
BTN = "#FF4FA3"
BTN_HOVER = "#E13B8B"
TEXT = "#FFF0F6"
ENTRY = "#6A1B5E"
ACCENT = "#FFB6D9"
SIDEBAR = "#22092C"


class NumericalMethodsApp(
    ctk.CTk,
    RootMethods,
    MatrixMethods
): 

    def __init__(self):
        super().__init__()

        self.title("Numericals")
        self.geometry("1280x720")
        self.minsize(1000, 650)
        self.configure(fg_color=BG)

        x = sp.Symbol('x')
        expr = sp.sin(x)

#sidebar
        self.sidebar = ctk.CTkFrame(
            self,
            width=230,
            fg_color=SIDEBAR
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        title = ctk.CTkLabel(
            self.sidebar,
            text="NUMERICALS",
            font=("Arial", 28, "bold"),
            text_color=TEXT
        )
        title.pack(pady=30)

        self.sidebar_buttons_frame = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )
        self.sidebar_buttons_frame.pack(fill="x", padx=10)

#main frame
        self.main_frame = ctk.CTkFrame(self, fg_color=BG)
        self.main_frame.pack(fill="both", expand=True)

        self.show_welcome()

#utilities
    def clear_main(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def load_sidebar_menu(self):

        for widget in self.sidebar_buttons_frame.winfo_children():
            widget.destroy()

        menu_buttons = [
            ("Home", self.show_selection_page),
            ("Root Finding", self.show_root_menu),
            ("Matrices", self.show_matrix_menu)
        ]

        for text, command in menu_buttons:
            btn = ctk.CTkButton(
                self.sidebar_buttons_frame,
                text=text,
                command=command,
                fg_color=BTN,
                hover_color=BTN_HOVER,
                height=45,
                font=("Arial", 15, "bold")
            )
            btn.pack(fill="x", pady=7)


    def parse_function(self, expression):

        x = sp.Symbol('x')
        expression = expression.replace("^", "**")
        allowed = {

            'x': x,

            'sin': sp.sin,
            'cos': sp.cos,
            'tan': sp.tan,

            'asin': sp.asin,
            'acos': sp.acos,
            'atan': sp.atan,

            'sinh': sp.sinh,
            'cosh': sp.cosh,
            'tanh': sp.tanh,

            'exp': sp.exp,
            'log': sp.log,
            'ln': sp.log,

            'sqrt': sp.sqrt,
            'abs': sp.Abs,

            'pi': sp.pi,
            'e': sp.E
        }

        try:

            expr = sp.sympify(
                expression,
                locals=allowed
            )

            func = sp.lambdify(
                x,
                expr,
                modules=['numpy']
            )

            return func

        except Exception as e:

            raise Exception(
                f"Invalid function input:\n{e}"
            )

    def create_table(self, parent, columns):

        frame = ctk.CTkFrame(parent, fg_color=CARD)
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        tree = ttk.Treeview(
            frame,
            columns=columns,
            show='headings',
            height=14
        )

        style = ttk.Style()
        style.theme_use("default")

        style.configure(
            "Treeview",
            background="#4A154B",
            foreground="white",
            fieldbackground="#4A154B",
            rowheight=30,
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#FF4FA3",
            foreground="white",
            font=("Arial", 11, "bold")
        )

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120, anchor="center")

        scrollbar = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=tree.yview
        )

        tree.configure(yscrollcommand=scrollbar.set)

        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        return tree

    def popup_graph(self, func, roots=None):

        popup = ctk.CTkToplevel(self)
        popup.title("Function Graph")
        popup.geometry("950x600")
        popup.configure(fg_color=BG)

        frame = ctk.CTkFrame(
            popup,
            fg_color=CARD,
            corner_radius=15
        )
        frame.pack(fill="both", expand=True, padx=15, pady=15)

        fig = Figure(figsize=(9, 5), dpi=100)
        ax = fig.add_subplot(111)

        fig.patch.set_facecolor("#4A154B")
        ax.set_facecolor("#FFF0F6")

        x = np.linspace(-20, 20, 2000)

        try:
            y = func(x)

            ax.plot(x, y, linewidth=3)

            ax.axhline(0, color='black', linewidth=1.5)
            ax.axvline(0, color='black', linewidth=1.5)


            if roots:
                root = float(roots[-1])

                try:
                    y_root = func(root)

                    if np.isfinite(y_root):
                        ax.scatter(
                            [root],
                            [y_root],
                            color="red",
                            s=120,
                            zorder=10
                        )

                        ax.annotate(
                            f"Root = {round(root, 6)}",
                            xy=(root, y_root),
                            xytext=(10, 10),
                            textcoords="offset points",
                            fontsize=11,
                            fontweight="bold",
                            color="red"
                        )
                except:
                    pass

            ax.grid(True)

            ax.set_title(
                "Function Graph",
                fontsize=16,
                fontweight="bold"
            )

            canvas = FigureCanvasTkAgg(
                fig,
                master=frame
            )

            canvas.draw()
            canvas.get_tk_widget().pack(
                fill="both",
                expand=True
            )

        except Exception as e:
            messagebox.showerror("Graph Error", str(e))

#welcome page
    def show_welcome(self):

        self.clear_main()

        frame = ctk.CTkFrame(
            self.main_frame,
            fg_color=BG
        )
        frame.pack(fill="both", expand=True)

        title = ctk.CTkLabel(
            frame,
            text="Welcome!!",
            font=("Arial", 40, "bold"),
            text_color=TEXT
        )
        title.pack(pady=130)


        proceed = ctk.CTkButton(
            frame,
            text="Proceed",
            width=220,
            height=55,
            font=("Arial", 20, "bold"),
            fg_color=BTN,
            hover_color=BTN_HOVER,
            command=lambda: [
                self.load_sidebar_menu(),
                self.show_selection_page()
            ]
        )
        proceed.pack(pady=45)

#selection page
    def show_selection_page(self):

        self.clear_main()

        frame = ctk.CTkFrame(
            self.main_frame,
            fg_color=BG
        )
        frame.pack(fill="both", expand=True)

        title = ctk.CTkLabel(
            frame,
            text="Choose a Category",
            font=("Arial", 35, "bold")
        )
        title.pack(pady=100)

        quote = ctk.CTkLabel(
            frame,
            text="“The essence of mathematics is not to make simple things complicated, but to make complicated things simple.”",
            font=("Arial", 20, "italic")
        )
        quote.pack(pady=50)


if __name__ == "__main__":

    app = NumericalMethodsApp()
    app.mainloop() 