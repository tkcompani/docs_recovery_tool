from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QLabel, QMessageBox, QTableWidget,
    QTableWidgetItem, QHeaderView
)

from recovery.deleted_files import scan_deleted_files
from core.fs_detector import detect_filesystem
import subprocess

DEVICE = r"\\.\PhysicalDrive0"
OFFSET = "0000239616"
REPORTS = r"C:\ScanReports"

class MainWindow(QWidget):
    def __ini__(self):
        super().__init__()
        print("main widget initialized")

        self.setWindowTitle("Document Recovery Tool")
        self.resize(800, 500)

        layout = QVBoxLayout(self)

        self.info_label = QLabel("Click scan to list deleted files")
        layout.addwidget(self.info_label)

        self.scan_btn = QPushButton("Scan Deleted Files")
        self.scan_btn.clicked.connect(self.run_scan)
 
        layout.addwidget(self.scan_btn)

        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels(["Inode", "File Path"])
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)

        layout.addwidget(self.table)

        self.setLayout(layout)

    def run_scan(self):
        try:
            fs =detect_filesystem(DEVICE, OFFSET)
            report = scan_deleted_files(DEVICE, OFFSET, REPORTS)

            QMessageBox.information(
                self,
                "Scan Complete",
                f"FileSystem: {fs}"
            )

            #run directly
            cmd = ["fls", "-o", OFFSET, "-rdp", DEVICE]
            result = subprocess.run(cmd, capture_output=True, text=True)

            if result.returncode != 0:
                raise RuntimeError(result.stderr)

            lines = result.stdout.splitlines()

            for line in lines:
                inode, path = self.parse_fls_line(line)
                row = self.table.rowCount()
                self.table.insertRow(row)
                self.table.setItem(row, 0, QTableWidgetItem(Inode))
                self.table.setItem(row, 1, QTableWidgetItem(path))

            QMessageBox.information(
                self,
                "Scan Complete",
                f"Deleted files found: {len(lines)}"
            )

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def parse_fls_line(self, line):
        parts = line.split(":")
        inode = parts[0].split()[-1]
        path = parts[1].strip()

        return inode, path

