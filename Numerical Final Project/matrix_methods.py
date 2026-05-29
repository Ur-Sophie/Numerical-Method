import customtkinter as ctk
from tkinter import messagebox
import numpy as np
import sympy as sp

BG = "#2D0B3F"
CARD = "#4A154B"
TEXT = "#FFF0F6"
ENTRY = "#6A1B5E"
ACCENT = "#FFB6D9"
BTN = "#FF4FA3"
BTN_HOVER = "#E13B8B"


class MatrixMethods:

#matrix menu
    def show_matrix_menu(self):
        self.clear_main()

        frame = ctk.CTkFrame(self.main_frame, fg_color=BG)
        frame.pack(fill="both", expand=True)

        title = ctk.CTkLabel(
            frame,
            text="Matrix Operations",
            font=("Arial", 30, "bold")
        )
        title.pack(pady=20)

        operations = [
            ("1. Matrix Addition", "addition"),
            ("2. Matrix Multiplication", "multiplication"),
            ("3. Adjoint Matrix", "adjoint"),
            ("4. Inverse Matrix", "inverse"),
            ("5. Determinants", "determinant"),
            ("6. Power of Matrix", "power"),
            ("7. Matrix Equations", "equations"),
            ("8. Transpose of Matrix", "transpose")
        ]

        for text, op in operations:
            btn = ctk.CTkButton(
                frame,
                text=text,
                width=450,
                height=50,
                font=("Arial", 17, "bold"),
                fg_color="#C026D3",
                hover_color="#A21CAF",
                command=lambda o=op: self.show_matrix_operation(o)
            )
            btn.pack(pady=8)

#matrix operation
    def show_matrix_operation(self, operation):
        self.clear_main()

        frame = ctk.CTkFrame(
            self.main_frame,
            fg_color=BG
        )
        frame.pack(fill="both", expand=True, padx=20, pady=20)

        titles = {
            "addition": "Matrix Addition",
            "multiplication": "Matrix Multiplication",
            "adjoint": "Adjoint Matrix",
            "inverse": "Inverse Matrix",
            "determinant": "Determinant",
            "power": "Power of Matrix",
            "equations": "Matrix Equations",
            "transpose": "Transpose of Matrix"
        }

        title = ctk.CTkLabel(
            frame,
            text=titles[operation],
            font=("Arial", 32, "bold"),
            text_color=TEXT
        )
        title.pack(pady=(10, 20))

        instruction = ctk.CTkLabel(
            frame,
            text=(
                "Input Example: 1 2 3; 4 5 6; 7 8 9\n"
                "Use spaces between numbers and semicolon (;) for rows"
            ),
            font=("Arial", 15),
            text_color=ACCENT,
            justify="center"
        )
        instruction.pack(pady=(0, 15))

#container
        matrix_container = ctk.CTkFrame(
            frame,
            fg_color="transparent"
        )
        matrix_container.pack(fill="x", pady=10)

#matrix a
        matrix_a_frame = ctk.CTkFrame(
            matrix_container,
            fg_color=CARD,
            corner_radius=15
        )
        matrix_a_frame.pack(
            side="left",
            expand=True,
            fill="both",
            padx=10
        )

        lbl_a = ctk.CTkLabel(
            matrix_a_frame,
            text="MATRIX A",
            font=("Arial", 18, "bold")
        )
        lbl_a.pack(pady=10)

        matrix_a = ctk.CTkTextbox(
            matrix_a_frame,
            width=320,
            height=120,
            font=("Consolas", 14),
            fg_color=ENTRY,
            text_color="white"
        )
        matrix_a.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )


#matrix b
        matrix_b = None

        if operation in [
            "addition",
            "multiplication",
            "equations"
        ]:
            matrix_b_frame = ctk.CTkFrame(
                matrix_container,
                fg_color=CARD,
                corner_radius=15
            )
            matrix_b_frame.pack(
                side="left",
                expand=True,
                fill="both",
                padx=10
            )

            lbl_b = ctk.CTkLabel(
                matrix_b_frame,
                text="MATRIX B",
                font=("Arial", 18, "bold")
            )
            lbl_b.pack(pady=10)

            matrix_b = ctk.CTkTextbox(
                matrix_b_frame,
                width=320,
                height=120,
                font=("Consolas", 14),
                fg_color=ENTRY,
                text_color="white"
            )
            matrix_b.pack(
                fill="both",
                expand=True,
                padx=15,
                pady=15
            )

            if operation == "equations":

                equation_type = ctk.CTkOptionMenu(
                    frame,
                    values=["AX = B", "XA = B"],
                    font=("Arial", 16),
                    fg_color=ENTRY,
                    button_color=BTN,
                    button_hover_color=BTN_HOVER
                )
                equation_type.pack(pady=10)

#power 
        power_entry = None

        if operation == "power":
            power_entry = ctk.CTkEntry(
                frame,
                placeholder_text="Enter Matrix Power",
                width=250,
                height=45,
                font=("Arial", 16),
                fg_color=ENTRY
            )
            power_entry.pack(pady=15)

#result box
        result_frame = ctk.CTkFrame(
            frame,
            fg_color=CARD,
            corner_radius=15
        )
        result_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=20
        )

        lbl_res = ctk.CTkLabel(
            result_frame,
            text="RESULT",
            font=("Arial", 20, "bold")
        )
        lbl_res.pack(pady=(10, 5))

        horizontal_container = ctk.CTkFrame(result_frame, fg_color="transparent")
        horizontal_container.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        result_box = ctk.CTkTextbox(
            horizontal_container,
            height=150,
            width=500,
            font=("Consolas", 16),
            fg_color="#2E073F",
            text_color="#00FFAA"
        )
        result_box.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 15)
        )

#parse matrix
        def parse_matrix(text):
            rows = text.strip().split(';')
            matrix = []

            for row in rows:
                if row.strip():
                    matrix.append([float(sp.sympify(x)) for x in row.split()])

            matrix = np.array(matrix, dtype=float)

            if matrix.ndim == 1:
                matrix = matrix.reshape(-1, 1)

            return matrix

#solve
        def solve():
            result_box.delete("1.0", "end")
            try:
                A = parse_matrix(
                    matrix_a.get("1.0", "end")
                )

                if matrix_b:
                    B = parse_matrix(
                        matrix_b.get("1.0", "end")
                    )

#operations
                if operation == "addition":
                    result = A + B
                elif operation == "multiplication":
                    result = np.matmul(A, B)
                elif operation == "adjoint":

                    if A.shape[0] != A.shape[1]:
                        raise ValueError("Adjoint only works for square matrices.")

                    n = A.shape[0]

                    cofactor = np.zeros((n, n))

                    for i in range(n):
                        for j in range(n):

                            minor = np.delete(np.delete(A, i, axis=0), j, axis=1)
                            cofactor[i][j] = ((-1) ** (i + j)) * np.linalg.det(minor)

                    result = cofactor.T
                elif operation == "inverse":

                    # must be square matrix
                    if A.shape[0] != A.shape[1]:
                        raise ValueError("Inverse only works for square matrices.")

                    det = np.linalg.det(A)

                    if det == 0:
                        raise ValueError("Matrix is not invertible.")

                    result = np.linalg.inv(A)
                elif operation == "determinant":
                    result = np.linalg.det(A)
                elif operation == "power":
                    power = int(power_entry.get())
                    result = np.linalg.matrix_power(A, power)
                elif operation == "equations":
                    A = np.array(A, dtype=float)
                    B = np.array(B, dtype=float)

                    if A.shape[0] != A.shape[1]:
                        raise ValueError("A must be a square matrix.")

                    eq = equation_type.get()
                    b_flat = B.flatten()

                    if eq not in ["AX = B", "XA = B"]:
                        raise ValueError("Select AX = B or XA = B")

                    detA = np.linalg.det(A)


                    if abs(detA) > 1e-10:
                        A_inv = np.linalg.inv(A)

                        if eq == "AX = B":
                            result = A_inv.dot(B)
                        elif eq == "XA = B":
                            result = B.dot(A_inv)

                        result = np.round(result, 6)
                        result = np.where(np.abs(result) < 1e-10, 0, result)

                        formatted_rows = []

                        if result.ndim == 1:
                            row_string = " ".join(f"{num:g}" for num in result)
                            formatted_rows.append(row_string)
                        else:
                            for row in result:
                                row_string = " ".join(f"{num:g}" for num in row)
                                formatted_rows.append(row_string)

                        formatted_text = (
                            f"det(A) = {detA:.6f}\n\n"
                            "System is CONSISTENT\n"
                            "Unique Solution Exists\n\n"
                            "X =\n"
                            + "\n".join(formatted_rows)
                        )

                        result_box.insert("end", formatted_text)
                        return

                    else:
                        adjA = sp.Matrix(A).adjugate()
                        Bsym = sp.Matrix(B.tolist())  # Structural compatibility with SymPy

                        # Change order of multiplication based on equation type
                        if eq == "AX = B":
                            product = adjA * Bsym
                            condition_string = "(adj A)B"
                        else:
                            product = Bsym * adjA
                            condition_string = "B(adj A)"

                        zero_matrix = sp.zeros(*product.shape)

                        formatted_text = f"det(A) = 0\n\n"

                        if product != zero_matrix:
                            formatted_text += (
                                "System is INCONSISTENT\n"
                                "No Solution Exists\n\n"
                                f"{condition_string} ≠ 0"
                            )
                        else:
                            formatted_text += (
                                f"{condition_string} = 0\n\n"
                                "System may have:\n"
                                "• Infinite Solutions\n"
                                "OR\n"
                                "• No Solution"
                            )

                        result_box.insert("end", formatted_text)
                        return
                elif operation == "transpose":
                    result = A.T

                rounded_result = np.round(result, 6)
                rounded_result = np.where(np.abs(rounded_result) < 1e-10, 0, rounded_result)
                
                if np.isscalar(rounded_result) or rounded_result.ndim == 0:

                    formatted_text = f"{float(rounded_result):g}"

                elif rounded_result.ndim == 1:

                    formatted_text = " ".join(
                        f"{num:g}" for num in rounded_result
                    )

                else:

                    formatted_rows = []

                    for row in rounded_result:

                        row_string = " ".join(
                            f"{num:g}" for num in row
                        )

                        formatted_rows.append(row_string)

                    formatted_text = "\n".join(formatted_rows)

                result_box.insert("end", formatted_text)

            except Exception as e:
                messagebox.showerror(
                    "Matrix Error",
                    str(e)
                )

#solve button   
        solve_btn = ctk.CTkButton(
            horizontal_container,
            text="SOLVE",
            width=180,
            height=150,
            font=("Arial", 18, "bold"),
            fg_color=BTN,
            hover_color=BTN_HOVER,
            command=solve
        )
        solve_btn.pack(side="right", fill="y")
