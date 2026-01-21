import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QTabWidget, QLabel, QLineEdit,
    QPushButton, QGridLayout, QHBoxLayout, QRadioButton, QMessageBox,
    QGroupBox, QTextEdit
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

# Kelas utama yang mengatur jendela dan tab
class LinearAlgebraCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Kalkulator Aljabar Linear (Logika Sesuai PDF)")
        self.setFixedSize(700, 750) # <-- UKURAN DIPERBESAR DI SINI
        
        # Menerapkan stylesheet dari file kalkulator_Matriks.py
        self.setStyleSheet("""
            QWidget {
                background-color: #2c3e50; color: #ecf0f1; font-family: Arial; font-size: 11pt;
            }
            QGroupBox {
                background-color: #34495e; border: 1px solid #5d6d7e; border-radius: 8px; 
                margin-top: 15px; font-weight: bold;
            }
            QGroupBox::title {
                subcontrol-origin: margin; subcontrol-position: top center; padding: 0 10px;
                background-color: #3498db; color: white; border-radius: 5px;
            }
            QLineEdit, QTextEdit {
                background-color: #5d6d7e; color: #ecf0f1; border: 1px solid #7f8c8d;
                border-radius: 5px; padding: 5px;
            }
            QPushButton {
                color: white; border: none; border-radius: 8px; padding: 10px 15px;
                font-weight: bold; margin-top: 5px;
            }
            #calculateButton { background-color: #27ae60; }
            #calculateButton:hover { background-color: #229954; }
            QTabWidget::pane { border-top: 2px solid #3498db; }
            QTabBar::tab {
                background: #34495e; color: #ecf0f1; padding: 10px;
                border: 1px solid #5d6d7e; border-bottom-color: #3498db;
            }
            QTabBar::tab:selected { background: #3498db; color: white; font-weight: bold; }
            QTextEdit#resultOutput {
                background-color: #283747; font-family: "Courier New"; color: #ffffff;
            }
        """)
        
        main_layout = QVBoxLayout(self)
        tabs = QTabWidget()
        tabs.addTab(SPLTab(), "Solver Sistem Persamaan Linear")
        tabs.addTab(VectorTab(), "Kalkulator Operasi Vektor")
        main_layout.addWidget(tabs)
        self.setLayout(main_layout)

# 📝 Kelas untuk Tab Solver SPL
class SPLTab(QWidget):
    def __init__(self):
        super().__init__()
        self.matrix_entries = []
        self.vector_entries = []
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignTop)

        input_group = QGroupBox("Input Sistem Persamaan Linear (Ax = b)")
        input_layout = QVBoxLayout()
        size_layout = QHBoxLayout()
        self.radio_2x2 = QRadioButton("Sistem 2x2"); self.radio_3x3 = QRadioButton("Sistem 3x3")
        self.radio_3x3.setChecked(True); self.radio_2x2.toggled.connect(self.create_entries)
        size_layout.addStretch(); size_layout.addWidget(self.radio_2x2); size_layout.addWidget(self.radio_3x3); size_layout.addStretch()
        input_layout.addLayout(size_layout)
        self.entries_grid = QGridLayout(); self.entries_grid.setSpacing(10)
        input_layout.addLayout(self.entries_grid)
        input_group.setLayout(input_layout)

        op_group = QGroupBox("Operasi")
        op_layout = QVBoxLayout()
        solve_button = QPushButton("Analisis & Hitung Solusi"); solve_button.setObjectName("calculateButton")
        solve_button.clicked.connect(self.solve_spl)
        op_layout.addWidget(solve_button)
        op_group.setLayout(op_layout)
        
        result_group = QGroupBox("Hasil Analisis")
        result_layout = QVBoxLayout()
        self.result_output = QTextEdit(); self.result_output.setObjectName("resultOutput"); self.result_output.setReadOnly(True)
        result_layout.addWidget(self.result_output)
        result_group.setLayout(result_layout)
        
        layout.addWidget(input_group); layout.addWidget(op_group); layout.addWidget(result_group, 1)
        self.create_entries()

    def create_entries(self):
        while self.entries_grid.count():
            item = self.entries_grid.takeAt(0); widget = item.widget()
            if widget: widget.deleteLater()
        self.matrix_entries.clear(); self.vector_entries.clear()
        
        size = 2 if self.radio_2x2.isChecked() else 3
        self.entries_grid.addWidget(QLabel("Matriks (A)"), 0, 0, 1, size, Qt.AlignCenter)
        self.entries_grid.addWidget(QLabel("Vektor (b)"), 0, size + 1, 1, 1, Qt.AlignCenter)
        
        for i in range(size):
            row_entries = []
            for j in range(size):
                entry = QLineEdit(); entry.setFixedWidth(50)
                self.entries_grid.addWidget(entry, i + 1, j); row_entries.append(entry)
            self.matrix_entries.append(row_entries)
            entry_b = QLineEdit(); entry_b.setFixedWidth(50)
            self.entries_grid.addWidget(entry_b, i + 1, size + 1); self.vector_entries.append(entry_b)

    def solve_spl(self):
        try:
            size = 2 if self.radio_2x2.isChecked() else 3
            A = np.array([[float(e.text() or 0) for e in row] for row in self.matrix_entries])
            b = np.array([float(e.text() or 0) for e in self.vector_entries])

            # =================================================================
            # PENERAPAN LOGIKA DARI PDF
            # =================================================================

            # 1. ATURAN CRAMER & SPL: Cek Determinan sebagai syarat utama
            det_A = np.linalg.det(A)
            
            # KASUS 1: Determinan TIDAK nol (Memenuhi Aturan Cramer)
            if not np.isclose(det_A, 0):
                # Selesaikan menggunakan metode yang direkomendasikan PDF (np.linalg.solve)
                x = np.linalg.solve(A, b)
                
                result_text = "ANALISIS SISTEM:\n"
                result_text += "---------------------------------\n"
                result_text += f"1. Determinan Matriks A:\n   det(A) = {det_A:.4f} (Tidak sama dengan 0)\n\n"
                result_text += "2. Aturan yang Berlaku:\n   Aturan Cramer. Sistem memiliki SOLUSI UNIK.\n\n"
                result_text += "3. Solusi (x) menggunakan np.linalg.solve():\n"
                variables = ['x', 'y', 'z']
                for i in range(size):
                    result_text += f"   {variables[i]} = {x[i]:.4f}\n"
                self.result_output.setText(result_text)
            
            # KASUS 2: Determinan ADALAH nol (Tidak bisa pakai Aturan Cramer)
            else:
                # 2. SPL HOMOGEN: Cek apakah sistem ini homogen (Ax = 0)
                is_homogen = np.all(np.isclose(b, 0))
                
                if is_homogen:
                    result_text = "ANALISIS SISTEM:\n"
                    result_text += "---------------------------------\n"
                    result_text += f"1. Determinan Matriks A:\n   det(A) = {det_A:.4f}\n\n"
                    result_text += "2. Aturan yang Berlaku:\n   Sistem Persamaan Linear HOMOGEN.\n\n"
                    result_text += "3. Kesimpulan:\n   Karena determinan nol, sistem ini memiliki\n"
                    result_text += "   TAK HINGGA SOLUSI (solusi non-trivial)\n"
                    result_text += "   selain solusi trivial (x=0, y=0, z=0)."
                    self.result_output.setText(result_text)
                
                # 3. SPL Non-Homogen dengan Determinan Nol
                else:
                    result_text = "ANALISIS SISTEM:\n"
                    result_text += "---------------------------------\n"
                    result_text += f"1. Determinan Matriks A:\n   det(A) = {det_A:.4f}\n\n"
                    result_text += "2. Aturan yang Berlaku:\n   Sistem Persamaan Linear (Non-Homogen).\n\n"
                    result_text += "3. Kesimpulan:\n   Karena determinan nol, sistem ini TIDAK MEMILIKI\n"
                    result_text += "   SOLUSI UNIK. Kemungkinannya adalah:\n"
                    result_text += "   - Tak Hingga Solusi, atau\n"
                    result_text += "   - Tidak Ada Solusi."
                    self.result_output.setText(result_text)

        except (ValueError, np.linalg.LinAlgError) as e:
            QMessageBox.critical(self, "Error", f"Input tidak valid atau terjadi kesalahan.\n\nDetail: {e}")

# 🔢 Kelas untuk Tab Operasi Vektor
class VectorTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self); layout.setAlignment(Qt.AlignTop)

        input_group = QGroupBox("Input Vektor & Skalar")
        input_layout = QGridLayout()
        self.u_entries = [QLineEdit() for _ in range(3)]; self.v_entries = [QLineEdit() for _ in range(3)]
        input_layout.addWidget(QLabel("Vektor u:"), 0, 0); [input_layout.addWidget(e, 0, i+1) for i, e in enumerate(self.u_entries)]
        input_layout.addWidget(QLabel("Vektor v:"), 1, 0); [input_layout.addWidget(e, 1, i+1) for i, e in enumerate(self.v_entries)]
        self.scalar_entry = QLineEdit(); input_layout.addWidget(QLabel("Skalar α:"), 2, 0); input_layout.addWidget(self.scalar_entry, 2, 1)
        input_group.setLayout(input_layout)

        op_group = QGroupBox("4. Operasi Vektor dengan NumPy")
        ops_layout = QGridLayout()
        buttons = {
            "u + v": self.add, "u - v": self.subtract, "α * u": self.scalar_mult,
            "Dot Product (u · v)": self.dot_product, "Cross Product (u × v)": self.cross_product,
            "Panjang ||u||": self.norm_u, "Panjang ||v||": self.norm_v, "Sudut (u, v)": self.angle,
            "Proyeksi u pada v": self.projection
        }
        row, col = 0, 0
        for text, func in buttons.items():
            button = QPushButton(text); button.clicked.connect(func)
            ops_layout.addWidget(button, row, col); col += 1
            if col > 2: col=0; row+=1
        op_group.setLayout(ops_layout)
        
        result_group = QGroupBox("Hasil")
        result_layout = QVBoxLayout()
        self.result_output = QTextEdit(); self.result_output.setObjectName("resultOutput"); self.result_output.setReadOnly(True)
        result_layout.addWidget(self.result_output)
        result_group.setLayout(result_layout)
        
        layout.addWidget(input_group); layout.addWidget(op_group); layout.addWidget(result_group, 1)

    def get_vectors(self):
        try:
            u = np.array([float(e.text() or 0) for e in self.u_entries])
            v = np.array([float(e.text() or 0) for e in self.v_entries])
            scalar = float(self.scalar_entry.text() or 0)
            return u, v, scalar
        except ValueError:
            QMessageBox.critical(self, "Error", "Input tidak valid. Harap masukkan hanya angka.")
            return None, None, None

    def format_result(self, operation, result, note=""):
        if isinstance(result, np.ndarray): res_str = np.array2string(result, formatter={'float_kind':lambda x: f"{x:.4f}"})
        else: res_str = f"{result:.4f}"
        self.result_output.setText(f"Operasi: {operation}\n"
                                   f"--------------------\n"
                                   f"Hasil: {res_str}\n\n{note}")

    def add(self):
        u, v, _ = self.get_vectors()
        if u is not None: self.format_result("Penjumlahan (u + v)", u + v)
    def subtract(self):
        u, v, _ = self.get_vectors()
        if u is not None: self.format_result("Pengurangan (u - v)", u - v)
    def scalar_mult(self):
        u, _, scalar = self.get_vectors()
        if u is not None: self.format_result("Perkalian Skalar (α * u)", scalar * u)
    def dot_product(self):
        u, v, _ = self.get_vectors()
        if u is not None: self.format_result("Dot Product (np.dot)", np.dot(u, v))
    def cross_product(self):
        u, v, _ = self.get_vectors()
        if u is not None: self.format_result("Cross Product (np.cross)", np.cross(u, v), "Catatan: Hanya valid untuk vektor 3D.")
    def norm_u(self):
        u, _, _ = self.get_vectors()
        if u is not None: self.format_result("Panjang/Norma ||u|| (np.linalg.norm)", np.linalg.norm(u))
    def norm_v(self):
        _, v, _ = self.get_vectors()
        if v is not None: self.format_result("Panjang/Norma ||v|| (np.linalg.norm)", np.linalg.norm(v))
    def angle(self):
        u, v, _ = self.get_vectors()
        if u is not None:
            norm_u, norm_v = np.linalg.norm(u), np.linalg.norm(v)
            if np.isclose(norm_u, 0) or np.isclose(norm_v, 0): self.result_output.setText("Sudut tidak terdefinisi untuk vektor nol."); return
            cos_theta = np.clip(np.dot(u, v) / (norm_u * norm_v), -1.0, 1.0)
            theta_deg = np.degrees(np.arccos(cos_theta))
            self.result_output.setText(f"Operasi: Sudut antara u dan v\n"
                                       f"--------------------\n"
                                       f"Hasil: {theta_deg:.4f}°\n\n"
                                       f"Logika: arccos(dot(u,v) / (norm(u)*norm(v)))")
    def projection(self):
        u, v, _ = self.get_vectors()
        if u is not None:
            v_norm_sq = np.dot(v, v)
            if np.isclose(v_norm_sq, 0): self.result_output.setText("Proyeksi pada vektor nol tidak terdefinisi."); return
            proj = (np.dot(u, v) / v_norm_sq) * v
            self.format_result("Proyeksi u pada v", proj, "Logika: (dot(u,v) / dot(v,v)) * v")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = LinearAlgebraCalculator()
    window.show()
    sys.exit(app.exec_())