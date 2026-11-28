
import tkinter as tk

from services.quan_ly_sinh_vien import QuanLySinhVien
from services.quan_ly_hoc_bong import QuanLyHocBong
from services.xet_duyet_hoc_bong import XetDuyetHocBong
from ui.giao_dien import GiaoDien


def main():
    ql_sv = QuanLySinhVien()
    ql_hb = QuanLyHocBong()
    ql_xet = XetDuyetHocBong()

    root = tk.Tk()

    app = GiaoDien(root, ql_sv, ql_hb, ql_xet)

    root.mainloop()


if __name__ == "__main__":
    main()
