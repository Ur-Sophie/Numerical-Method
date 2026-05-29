import customtkinter as ctk
from tkinter import messagebox
import sympy as sp

BG = "#2D0B3F"
CARD = "#4A154B"
BTN = "#FF4FA3"
BTN_HOVER = "#E13B8B"


class RootMethods:
    def __init__(self):

        self.symbol_x = sp.Symbol('x')
    def show_root_menu(self):
        self.clear_main()

        frame = ctk.CTkFrame(self.main_frame, fg_color=BG)
        frame.pack(fill="both", expand=True)

        title = ctk.CTkLabel(
            frame,
            text="Root Finding Methods",
            font=("Arial", 30, "bold")
        )
        title.pack(pady=20)

        methods = [
            ("Incremental Method", self.show_incremental),
            ("Bisection Method", self.show_bisection),
            ("False Position", self.show_false_position),
            ("Newton Raphson", self.show_newton),
            ("Secant Method", self.show_secant)
        ]

        for text, cmd in methods:
            ctk.CTkButton(
                frame,
                text=text,
                width=400,
                height=55,
                font=("Arial", 18, "bold"),
                fg_color=BTN,
                hover_color=BTN_HOVER,
                command=cmd
            ).pack(pady=10)


    def show_incremental(self):
        self.clear_main()

        title = ctk.CTkLabel(
            self.main_frame,
            text="Incremental Method",
            font=("Arial", 30, "bold")
        )
        title.pack(pady=10)

        input_frame = ctk.CTkFrame(self.main_frame, fg_color=CARD)
        input_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(input_frame, text="f(x):").grid(row=0, column=0)
        func_entry = ctk.CTkEntry(input_frame, width=300)
        func_entry.grid(row=0, column=1)

        ctk.CTkLabel(input_frame, text="xl:").grid(row=0, column=2)
        xl_entry = ctk.CTkEntry(input_frame, width=120)
        xl_entry.grid(row=0, column=3)

        ctk.CTkLabel(input_frame, text="delta x:").grid(row=0, column=4)
        dx_entry = ctk.CTkEntry(input_frame, width=120)
        dx_entry.grid(row=0, column=5)

        columns = [
            "Iter", "xl", "delta x", "xu",
            "f(xl)", "f(xu)", "f(xl).f(xu)", "Remark"
        ]

        table = self.create_table(self.main_frame, columns)

        def solve():
            for row in table.get_children():
                table.delete(row)

            func = self.parse_function(func_entry.get())

            try:
                xl = float(sp.sympify(xl_entry.get()))
                dx = float(sp.sympify(dx_entry.get()))

                roots = []
                iteration = 1

                while iteration <= 20:
                    xu = xl + dx

                    fxl = func(xl)
                    fxu = func(xu)

                    prod = fxl * fxu


                    if prod > 0:
                        remark = "Go to next interval"
                        table.insert('', 'end', values=(
                            iteration,
                            round(xl, 6),
                            round(dx, 6),
                            round(xu, 6),
                            round(fxl, 6),
                            round(fxu, 6),
                            round(prod, 6),
                            remark
                        ))
                        xl = xu

                    elif prod < 0:
                        remark = "Revert back to xl & consider smaller interval"
                        table.insert('', 'end', values=(
                            iteration,
                            round(xl, 6),
                            round(dx, 6),
                            round(xu, 6),
                            round(fxl, 6),
                            round(fxu, 6),
                            round(prod, 6),
                            remark
                        ))
                        # revert back
                        dx = dx / 10

                    else:
                        remark = "Exact root found"
                        table.insert('', 'end', values=(
                            iteration,
                            round(xl, 6),
                            round(dx, 6),
                            round(xu, 6),
                            round(fxl, 6),
                            round(fxu, 6),
                            round(prod, 6),
                            remark
                        ))
                        break

                    roots.append(xl)
                    iteration += 1

                self.popup_graph(func, roots)

            except Exception as e: 
                messagebox.showerror("Error", str(e))

        ctk.CTkButton(
            input_frame,
            text="Solve",
            command=solve,
            fg_color=BTN,
            hover_color=BTN_HOVER
        ).grid(row=0, column=6, padx=20)


    def show_bisection(self):
        self.clear_main()

        title = ctk.CTkLabel(
            self.main_frame,
            text="Bisection Method",
            font=("Arial", 30, "bold")
        )
        title.pack(pady=10)

        input_frame = ctk.CTkFrame(self.main_frame, fg_color=CARD)
        input_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(input_frame, text="f(x):").grid(row=0, column=0)
        func_entry = ctk.CTkEntry(input_frame, width=300)
        func_entry.grid(row=0, column=1)

        ctk.CTkLabel(input_frame, text="xl:").grid(row=0, column=2)
        xl_entry = ctk.CTkEntry(input_frame, width=120)
        xl_entry.grid(row=0, column=3)

        ctk.CTkLabel(input_frame, text="xu:").grid(row=0, column=4)
        xu_entry = ctk.CTkEntry(input_frame, width=120)
        xu_entry.grid(row=0, column=5)

        columns = [
            "Iter", "xl", "xr", "xu",
            "f(xl)", "f(xr)", "Ea"
        ]

        table = self.create_table(self.main_frame, columns)

        def solve():
            for row in table.get_children():
                table.delete(row)

            func = self.parse_function(func_entry.get())

            try:
                xl = float(sp.sympify(xl_entry.get()))
                xu = float(sp.sympify(xu_entry.get()))

                xr_old = None
                roots = []

                for i in range(1, 21):
                    xr = (xl + xu) / 2

                    fxl = func(xl)
                    fxr = func(xr)

                    if xr_old is None:
                        ea = "None"
                    else:
                        ea = abs((xr - xr_old) / xr) * 100
                        ea = round(ea, 6)

                    if fxl * fxr < 0:
                        xu = xr
                    else:
                        xl = xr

                    table.insert('', 'end', values=(
                        i,
                        round(xl, 6),
                        round(xr, 6),
                        round(xu, 6),
                        round(fxl, 6),
                        round(fxr, 6),
                        ea
                    ))

                    xr_old = xr
                    roots.append(xr)

                self.popup_graph(func, roots)

            except Exception as e:
                messagebox.showerror("Error", str(e))

        ctk.CTkButton(
            input_frame,
            text="Solve",
            command=solve,
            fg_color=BTN,
            hover_color=BTN_HOVER
        ).grid(row=0, column=6, padx=20)


    def show_false_position(self):
        self.clear_main()

        title = ctk.CTkLabel(
            self.main_frame,
            text="Regula Falsi / False Position",
            font=("Arial", 30, "bold")
        )
        title.pack(pady=10)

        input_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color=CARD
        )
        input_frame.pack(fill="x", padx=20, pady=10)

        entries = {}
        labels = ["f(x)", "xl", "xu"]

        for i, label in enumerate(labels):
            ctk.CTkLabel(
                input_frame,
                text=label
            ).grid(row=0, column=i * 2)

            ent = ctk.CTkEntry(
                input_frame,
                width=180
            )
            ent.grid(
                row=0,
                column=i * 2 + 1,
                padx=10
            )
            entries[label] = ent

        columns = [
            "Iter", "xl", "xu", "xr", "Ea %",
            "f(xl)", "f(xu)", "f(xr)", "f(xl)f(xr)", "Remark"
        ]

        table = self.create_table(
            self.main_frame,
            columns
        )

        def solve():
            for row in table.get_children():
                table.delete(row)

            try:
                x_sym = sp.Symbol('x')
                raw_input = entries["f(x)"].get().replace("^", "**")
                expr = sp.sympify(raw_input, locals={'x': x_sym})
                func = sp.lambdify(x_sym, expr, modules=['numpy'])
            except Exception as parse_err:
                messagebox.showerror("Parsing Error", f"Invalid function format: {parse_err}")
                return

            try:
                xl = float(sp.sympify(entries["xl"].get()))
                xu = float(sp.sympify(entries["xu"].get()))

                xr_old = None
                roots = []

                for i in range(1, 21):

                    # STORE CURRENT VALUES FIRST
                    current_xl = xl
                    current_xu = xu

                    fxl = func(current_xl)
                    fxu = func(current_xu)

                    # FALSE POSITION FORMULA
                    xr = (
                        current_xu * fxl -
                        current_xl * fxu
                    ) / (fxl - fxu) 

                    fxr = func(xr)

                    prod = fxl * fxr

                    # APPROXIMATE ERROR
                    if xr_old is None:
                        ea = "-----"
                    else:
                        ea = abs((xr - xr_old) / xr) * 100
                        ea = round(ea, 6)

                    # REMARKS
                    if prod < 0:

                        remark = "XR = XU"

                    elif prod > 0:

                        remark = "XR = XL"

                    else:

                        remark = "Exact Root"

                    # INSERT TABLE FIRST
                    table.insert('', 'end', values=(

                        i,

                        round(current_xl, 6),
                        round(current_xu, 6),
                        round(xr, 6),

                        ea,

                        round(fxl, 6),
                        round(fxu, 6),
                        round(fxr, 6),

                        round(prod, 6),

                        remark
                    ))

                    # UPDATE AFTER INSERTING
                    if prod < 0:
                        xu = xr

                    elif prod > 0:
                        xl = xr

                    xr_old = xr

                    roots.append(xr)

                    if isinstance(ea, float):
                        if ea < 0.001:
                            break

                self.popup_graph(func, roots)

            except Exception as e:
                messagebox.showerror("Error", str(e))

        btn = ctk.CTkButton(
            input_frame,
            text="Solve",
            command=solve,
            fg_color=BTN,
            hover_color=BTN_HOVER
        )
        btn.grid(row=0, column=6, padx=20)


    def show_newton(self):

        self.clear_main()

        title = ctk.CTkLabel(
            self.main_frame,
            text="Newton Raphson Method",
            font=("Arial", 30, "bold")
        )
        title.pack(pady=10)

        frame = ctk.CTkFrame(
            self.main_frame,
            fg_color=CARD
        )
        frame.pack(fill="x", padx=20, pady=10)

        entries = {}

        labels = ["f(x)", "xi"]

        for i, label in enumerate(labels):

            ctk.CTkLabel(
                frame,
                text=label
            ).grid(row=0, column=i * 2)

            ent = ctk.CTkEntry(
                frame,
                width=250
            )
            ent.grid(
                row=0,
                column=i * 2 + 1,
                padx=10
            )

            entries[label] = ent

        columns = [
            "Iter",
            "X",
            "Ea",
            "f(x)",
            "f'(x)"
        ]

        table = self.create_table(
            self.main_frame,
            columns
        )

        def solve():

            for row in table.get_children():
                table.delete(row)

            x_sym = sp.Symbol('x')

            # Parse user text cleanly using SymPy
            raw_input = entries["f(x)"].get().replace("^", "**")
            expr = sp.sympify(raw_input, locals={'x': x_sym})

            # Generate both callable numerical functions safely
            func = sp.lambdify(x_sym, expr, modules=['numpy'])

            derivative = sp.diff(expr, x_sym)
            dfunc = sp.lambdify(x_sym, derivative, modules=['numpy'])

            try:

                xi = float(sp.sympify(entries["xi"].get()))


                roots = []


                fxi = func(xi)
                dfxi = dfunc(xi)

                table.insert('', 'end', values=(

                    0,
                    round(xi, 6),
                    "-----",
                    round(fxi, 6),
                    round(dfxi, 6)

                ))

                roots.append(xi)


                for i in range(1, 21):

                    fxi = func(xi)
                    dfxi = dfunc(xi)

                    if dfxi == 0:
                        raise Exception(
                            "Derivative became zero."
                        )

                    # Newton Formula
                    xnew = xi - (fxi / dfxi)

                    # Book Ea formula
                    ea = abs(
                        (xnew - xi) / xnew * 100
                    )

                    fxnew = func(xnew)
                    dfxnew = dfunc(xnew)

                    # INSERT BOOK STYLE
                    table.insert('', 'end', values=(

                        i,
                        round(xnew, 6),
                        round(ea, 6),
                        round(fxnew, 6),
                        round(dfxnew, 6)

                    ))

                    roots.append(xnew)

                    # STOPPING CRITERION
                    if ea < 0.001:
                        break

                    xi = xnew

                self.popup_graph(func, roots)

            except Exception as e:

                messagebox.showerror(
                    "Error",
                    str(e)
                )

        btn = ctk.CTkButton(
            frame,
            text="Solve",
            command=solve,
            fg_color=BTN,
            hover_color=BTN_HOVER
        )

        btn.grid(
            row=0,
            column=5,
            padx=20
        )

    def show_secant(self):

        self.clear_main()

        title = ctk.CTkLabel(
            self.main_frame,
            text="Secant Method",
            font=("Arial", 30, "bold")
        )
        title.pack(pady=10)

        frame = ctk.CTkFrame(
            self.main_frame,
            fg_color=CARD
        )
        frame.pack(fill="x", padx=20, pady=10)

        entries = {}

        labels = ["f(x)", "x(i-1)", "xi"]

        for i, label in enumerate(labels):

            ctk.CTkLabel(
                frame,
                text=label
            ).grid(row=0, column=i * 2)

            ent = ctk.CTkEntry(
                frame,
                width=180
            )

            ent.grid(
                row=0,
                column=i * 2 + 1,
                padx=10
            )

            entries[label] = ent

        columns = [
            "Iteration",
            "x(i-1)",
            "xi",
            "x(i+1)",
            "Ea",
            "f(x(i-1))",
            "f(xi)",
            "f(x(i+1))"
        ]

        table = self.create_table(
            self.main_frame,
            columns
        )

        def solve():

            for row in table.get_children():
                table.delete(row)

            try:

                func = self.parse_function(
                    entries["f(x)"].get()
                )
                

                x_prev = float(sp.sympify(entries["x(i-1)"].get()))

                x_curr = float(sp.sympify(entries["xi"].get()))

                roots = []

                iteration = 1

                while iteration <= 20:

                    fx_prev = func(x_prev)
                    fx_curr = func(x_curr)


                    x_next = x_curr - (
                        (
                            fx_curr *
                            (x_curr - x_prev)
                        )
                        /
                        (
                            fx_curr - fx_prev
                        )
                    )

                    fx_next = func(x_next)

                    ea = abs(
                        (x_next - x_curr) / x_next
                    )


                    table.insert('', 'end', values=(

                        iteration,

                        round(x_prev, 6),
                        round(x_curr, 6),
                        round(x_next, 6),

                        round(ea, 6),

                        round(fx_prev, 6),
                        round(fx_curr, 6),
                        round(fx_next, 6)
                    ))

                    roots.append(x_next)

                    if ea < 0.001:
                        break

                    # UPDATE VALUES
                    x_prev = x_curr
                    x_curr = x_next

                    iteration += 1

                self.popup_graph(
                    func,
                    roots
                )

            except Exception as e:

                messagebox.showerror(
                    "Error",
                    str(e)
                )

        btn = ctk.CTkButton(
            frame,
            text="Solve",
            command=solve,
            fg_color=BTN,
            hover_color=BTN_HOVER
        )

        btn.grid(
            row=0,
            column=6,
            padx=20
        )