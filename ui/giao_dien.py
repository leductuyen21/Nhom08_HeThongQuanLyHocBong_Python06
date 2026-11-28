
import tkinter as tk
from tkinter import ttk, messagebox

from models.sinh_vien import SinhVien
from models.hoc_bong import HocBong
from models.ho_so_hoc_bong import HoSoHocBong
from models.thong_ke import ThongKe


class GiaoDien:
    def __init__(self, root, ql_sv, ql_hb, ql_xet):
        self.root = root
        self.ql_sv = ql_sv
        self.ql_hb = ql_hb
        self.ql_xet = ql_xet

        self.mau_nen = "#F1F5F9"
        self.mau_trang = "#FFFFFF"
        self.mau_chu = "#172554"
        self.mau_xanh = "#2563EB"
        self.mau_xanh_dam = "#172554"
        self.mau_xanh_la = "#16A34A"
        self.mau_do = "#DC2626"
        self.mau_cam = "#D97706"
        self.mau_xam = "#64748B"

        self.root.title("HỆ THỐNG QUẢN LÝ HỌC BỔNG")
        self.root.geometry("1250x750")
        self.root.minsize(1050, 650)
        self.root.configure(bg=self.mau_nen)

        self.tao_style()
        self.tao_giao_dien()
        self.trang_chu()

    # ================= STYLE =================

    def tao_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground="#334155",
            rowheight=35,
            fieldbackground="white",
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#E2E8F0",
            foreground="#172554",
            font=("Arial", 10, "bold"),
            padding=10
        )

        style.map(
            "Treeview",
            background=[("selected", "#DBEAFE")],
            foreground=[("selected", "#172554")]
        )

        style.configure(
            "TCombobox",
            padding=7,
            font=("Arial", 10)
        )

    # ================= GIAO DIEN CHUNG =================

    def tao_giao_dien(self):
        self.sidebar = tk.Frame(
            self.root,
            bg=self.mau_xanh_dam,
            width=235
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Logo
        tk.Label(
            self.sidebar,
            text="🎓",
            bg=self.mau_xanh_dam,
            fg="white",
            font=("Arial", 30)
        ).pack(pady=(25, 5))

        tk.Label(
            self.sidebar,
            text="SCHOLARSHIP",
            bg=self.mau_xanh_dam,
            fg="white",
            font=("Arial", 17, "bold")
        ).pack()

        tk.Label(
            self.sidebar,
            text="MANAGEMENT SYSTEM",
            bg=self.mau_xanh_dam,
            fg="#93C5FD",
            font=("Arial", 9)
        ).pack(pady=(2, 30))

        tk.Frame(
            self.sidebar,
            bg="#334155",
            height=1
        ).pack(fill="x", padx=20, pady=5)

        self.danh_sach_nut = {}

        danh_sach_menu = [
            ("⌂   Trang chủ", self.trang_chu),
            ("♙   Quản lý sinh viên", self.trang_sinh_vien),
            ("★   Quản lý học bổng", self.trang_hoc_bong),
            ("✚   Đăng ký học bổng", self.trang_dang_ky),
            ("✓   Xét duyệt học bổng", self.trang_xet_duyet),
            ("▤   Thống kê", self.trang_thong_ke)
        ]

        for ten, chuc_nang in danh_sach_menu:
            nut = tk.Button(
                self.sidebar,
                text=ten,
                command=lambda f=chuc_nang, n=ten: self.chuyen_trang(f, n),
                bg=self.mau_xanh_dam,
                fg="#CBD5E1",
                activebackground=self.mau_xanh,
                activeforeground="white",
                font=("Arial", 10),
                anchor="w",
                bd=0,
                padx=20,
                pady=15,
                cursor="hand2"
            )
            nut.pack(fill="x", padx=10, pady=3)
            self.danh_sach_nut[ten] = nut

        tk.Frame(
            self.sidebar,
            bg="#334155",
            height=1
        ).pack(fill="x", padx=20, pady=15)

        tk.Label(
            self.sidebar,
            text="PHIÊN BẢN 1.0",
            bg=self.mau_xanh_dam,
            fg="#94A3B8",
            font=("Arial", 9)
        ).pack(side="bottom", pady=20)

        # Khu vực nội dung
        self.content = tk.Frame(
            self.root,
            bg=self.mau_nen
        )
        self.content.pack(
            side="right",
            fill="both",
            expand=True
        )

        # Thanh trên cùng
        self.topbar = tk.Frame(
            self.content,
            bg="white",
            height=65
        )
        self.topbar.pack(fill="x")
        self.topbar.pack_propagate(False)

        tk.Label(
            self.topbar,
            text="HỆ THỐNG QUẢN LÝ HỌC BỔNG",
            bg="white",
            fg=self.mau_chu,
            font=("Arial", 13, "bold")
        ).pack(side="left", padx=30)

        tk.Label(
            self.topbar,
            text="QUẢN TRỊ HỆ THỐNG",
            bg="white",
            fg=self.mau_xam,
            font=("Arial", 9)
        ).pack(side="right", padx=30)

    def chuyen_trang(self, chuc_nang, ten):
        for ten_nut, nut in self.danh_sach_nut.items():
            nut.config(
                bg=self.mau_xanh_dam,
                fg="#CBD5E1"
            )

        self.danh_sach_nut[ten].config(
            bg=self.mau_xanh,
            fg="white"
        )

        chuc_nang()

    def xoa_noi_dung(self):
        for widget in self.content.winfo_children():
            if widget != self.topbar:
                widget.destroy()

    def tao_tieu_de(self, noi_dung, mo_ta=""):
        khung = tk.Frame(self.content, bg=self.mau_nen)
        khung.pack(fill="x", padx=30, pady=(25, 15))

        tk.Label(
            khung,
            text=noi_dung,
            bg=self.mau_nen,
            fg=self.mau_chu,
            font=("Arial", 21, "bold")
        ).pack(anchor="w")

        if mo_ta:
            tk.Label(
                khung,
                text=mo_ta,
                bg=self.mau_nen,
                fg=self.mau_xam,
                font=("Arial", 10)
            ).pack(anchor="w", pady=(5, 0))

    def tao_nut(self, parent, text, command, color=None):
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color or self.mau_xanh,
            fg="white",
            activebackground=color or self.mau_xanh,
            activeforeground="white",
            font=("Arial", 10, "bold"),
            bd=0,
            padx=15,
            pady=9,
            cursor="hand2"
        )

    def tao_bang(self, parent, columns, headings, widths=None):
        khung = tk.Frame(parent, bg="white")
        khung.pack(fill="both", expand=True, padx=30, pady=15)

        bang = ttk.Treeview(
            khung,
            columns=columns,
            show="headings"
        )

        for i, cot in enumerate(columns):
            bang.heading(cot, text=headings[i])
            rong = widths[i] if widths else 140
            bang.column(cot, width=rong, anchor="center")

        thanh_cuon = ttk.Scrollbar(
            khung,
            orient="vertical",
            command=bang.yview
        )
        bang.configure(yscrollcommand=thanh_cuon.set)

        bang.pack(side="left", fill="both", expand=True)
        thanh_cuon.pack(side="right", fill="y")

        bang.tag_configure(
            "duyet",
            foreground="#16A34A"
        )
        bang.tag_configure(
            "tu_choi",
            foreground="#DC2626"
        )
        bang.tag_configure(
            "cho",
            foreground="#D97706"
        )

        return bang

    def tao_the(self, parent, ten, gia_tri, mau):
        card = tk.Frame(
            parent,
            bg="white",
            height=125
        )
        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=8
        )
        card.pack_propagate(False)

        tk.Frame(
            card,
            bg=mau,
            height=5
        ).pack(fill="x")

        tk.Label(
            card,
            text=ten,
            bg="white",
            fg=self.mau_xam,
            font=("Arial", 10)
        ).pack(anchor="w", padx=18, pady=(15, 5))

        tk.Label(
            card,
            text=str(gia_tri),
            bg="white",
            fg=mau,
            font=("Arial", 25, "bold")
        ).pack(anchor="w", padx=18)

    # ================= TRANG CHU =================

    def trang_chu(self):
        self.xoa_noi_dung()
        self.tao_tieu_de(
            "TỔNG QUAN HỆ THỐNG",
            "Theo dõi tình hình quản lý và xét duyệt học bổng"
        )

        thong_ke = ThongKe()
        thong_ke.tinh_thong_ke(
            self.ql_xet.danh_sach,
            self.ql_hb.danh_sach
        )

        khung = tk.Frame(self.content, bg=self.mau_nen)
        khung.pack(fill="x", padx=22, pady=10)

        self.tao_the(
            khung,
            "TỔNG SINH VIÊN",
            len(self.ql_sv.danh_sach),
            self.mau_xanh
        )

        self.tao_the(
            khung,
            "TỔNG HỌC BỔNG",
            len(self.ql_hb.danh_sach),
            self.mau_xanh_la
        )

        self.tao_the(
            khung,
            "TỔNG HỒ SƠ",
            thong_ke.tong_ho_so,
            self.mau_cam
        )

        self.tao_the(
            khung,
            "HỒ SƠ ĐÃ DUYỆT",
            thong_ke.so_ho_so_duoc_duyet,
            "#0D9488"
        )

        # Khu vực giới thiệu
        khung_chao = tk.Frame(
            self.content,
            bg="white",
            padx=25,
            pady=25
        )
        khung_chao.pack(fill="x", padx=30, pady=25)

        tk.Label(
            khung_chao,
            text="CHÀO MỪNG ĐẾN VỚI HỆ THỐNG!",
            bg="white",
            fg=self.mau_chu,
            font=("Arial", 17, "bold")
        ).pack(anchor="w")

        tk.Label(
            khung_chao,
            text=(
                "Hệ thống hỗ trợ quản lý thông tin sinh viên, học bổng, "
                "đăng ký và xét duyệt hồ sơ học bổng.\n"
                "Bạn có thể sử dụng thanh menu bên trái để truy cập "
                "các chức năng của chương trình."
            ),
            bg="white",
            fg="#475569",
            font=("Arial", 11),
            justify="left",
            wraplength=850
        ).pack(anchor="w", pady=15)

        # Thống kê trạng thái
        khung_trang_thai = tk.Frame(
            self.content,
            bg="white",
            padx=25,
            pady=20
        )
        khung_trang_thai.pack(fill="x", padx=30, pady=5)

        tk.Label(
            khung_trang_thai,
            text="TÌNH HÌNH XỬ LÝ HỒ SƠ",
            bg="white",
            fg=self.mau_chu,
            font=("Arial", 13, "bold")
        ).pack(anchor="w", pady=(0, 15))

        noi_dung = [
            ("Đã duyệt", thong_ke.so_ho_so_duoc_duyet, self.mau_xanh_la),
            ("Từ chối", thong_ke.so_ho_so_tu_choi, self.mau_do),
            ("Chờ xét duyệt", thong_ke.so_ho_so_cho_duyet, self.mau_cam)
        ]

        for ten, so_luong, mau in noi_dung:
            dong = tk.Frame(khung_trang_thai, bg="white")
            dong.pack(fill="x", pady=5)

            tk.Label(
                dong,
                text=ten,
                bg="white",
                fg="#475569",
                font=("Arial", 10),
                width=20,
                anchor="w"
            ).pack(side="left")

            tk.Label(
                dong,
                text=str(so_luong) + " hồ sơ",
                bg="white",
                fg=mau,
                font=("Arial", 10, "bold")
            ).pack(side="left")

    # ================= QUAN LY SINH VIEN =================

    def trang_sinh_vien(self):
        self.xoa_noi_dung()
        self.tao_tieu_de(
            "QUẢN LÝ SINH VIÊN",
            "Thêm, chỉnh sửa, tìm kiếm và quản lý thông tin sinh viên"
        )

        khung_tim = tk.Frame(self.content, bg=self.mau_nen)
        khung_tim.pack(fill="x", padx=30, pady=10)

        tk.Label(
            khung_tim,
            text="Tìm kiếm:",
            bg=self.mau_nen,
            fg=self.mau_chu,
            font=("Arial", 10, "bold")
        ).pack(side="left")

        self.o_tim_kiem = tk.Entry(
            khung_tim,
            font=("Arial", 11),
            width=30,
            relief="solid",
            bd=1
        )
        self.o_tim_kiem.pack(side="left", padx=10, ipady=7)

        self.tao_nut(
            khung_tim,
            "Tìm kiếm",
            self.tim_kiem_sinh_vien
        ).pack(side="left", padx=4)

        self.tao_nut(
            khung_tim,
            "Làm mới",
            self.hien_thi_sinh_vien,
            self.mau_xam
        ).pack(side="left", padx=4)

        khung_nut = tk.Frame(self.content, bg=self.mau_nen)
        khung_nut.pack(fill="x", padx=30, pady=8)

        self.tao_nut(
            khung_nut,
            "+ Thêm sinh viên",
            self.them_sinh_vien,
            self.mau_xanh_la
        ).pack(side="left", padx=4)

        self.tao_nut(
            khung_nut,
            "Sửa thông tin",
            self.sua_sinh_vien,
            self.mau_cam
        ).pack(side="left", padx=4)

        self.tao_nut(
            khung_nut,
            "Xóa sinh viên",
            self.xoa_sinh_vien,
            self.mau_do
        ).pack(side="left", padx=4)

        self.bang = self.tao_bang(
            self.content,
            ("ma", "ten", "lop", "gpa", "diem"),
            ("Mã sinh viên", "Họ tên", "Lớp", "GPA", "Điểm rèn luyện"),
            (140, 250, 130, 100, 160)
        )

        self.hien_thi_sinh_vien()

    def hien_thi_sinh_vien(self):
        for item in self.bang.get_children():
            self.bang.delete(item)

        for sv in self.ql_sv.danh_sach:
            self.bang.insert(
                "",
                "end",
                iid=sv.ma_sv,
                values=(
                    sv.ma_sv,
                    sv.ho_ten,
                    sv.lop,
                    sv.gpa,
                    sv.diem_ren_luyen
                )
            )

    def tim_kiem_sinh_vien(self):
        tu_khoa = self.o_tim_kiem.get().strip().lower()

        for item in self.bang.get_children():
            self.bang.delete(item)

        for sv in self.ql_sv.danh_sach:
            if (
                tu_khoa in sv.ma_sv.lower()
                or tu_khoa in sv.ho_ten.lower()
                or tu_khoa in sv.lop.lower()
            ):
                self.bang.insert(
                    "",
                    "end",
                    iid=sv.ma_sv,
                    values=(
                        sv.ma_sv,
                        sv.ho_ten,
                        sv.lop,
                        sv.gpa,
                        sv.diem_ren_luyen
                    )
                )

    def them_sinh_vien(self):
        self.mo_form_sinh_vien()

    def sua_sinh_vien(self):
        lua_chon = self.bang.selection()

        if not lua_chon:
            messagebox.showwarning(
                "Thông báo",
                "Vui lòng chọn sinh viên cần sửa!"
            )
            return

        ma_sv = self.bang.item(lua_chon[0], "values")[0]
        sv = self.ql_sv.tim_sinh_vien(ma_sv)

        if sv:
            self.mo_form_sinh_vien(sv)

    def xoa_sinh_vien(self):
        lua_chon = self.bang.selection()

        if not lua_chon:
            messagebox.showwarning(
                "Thông báo",
                "Vui lòng chọn sinh viên cần xóa!"
            )
            return

        ma_sv = self.bang.item(lua_chon[0], "values")[0]

        # Không xóa nếu sinh viên đã có hồ sơ
        for hs in self.ql_xet.danh_sach:
            if hs.ma_sv == ma_sv:
                messagebox.showwarning(
                    "Không thể xóa",
                    "Sinh viên này đã có hồ sơ học bổng.\n"
                    "Không thể xóa để tránh mất liên kết dữ liệu."
                )
                return

        if messagebox.askyesno(
            "Xác nhận",
            "Bạn có chắc chắn muốn xóa sinh viên này?"
        ):
            if self.ql_sv.xoa_sinh_vien(ma_sv):
                self.hien_thi_sinh_vien()
                messagebox.showinfo(
                    "Thành công",
                    "Đã xóa sinh viên!"
                )

    def mo_form_sinh_vien(self, sv=None):
        cua_so = tk.Toplevel(self.root)
        cua_so.title("Sửa sinh viên" if sv else "Thêm sinh viên")
        cua_so.geometry("440x490")
        cua_so.configure(bg="white")
        cua_so.resizable(False, False)
        cua_so.transient(self.root)
        cua_so.grab_set()

        tk.Label(
            cua_so,
            text="THÔNG TIN SINH VIÊN",
            bg="white",
            fg=self.mau_chu,
            font=("Arial", 17, "bold")
        ).pack(pady=20)

        khung = tk.Frame(cua_so, bg="white")
        khung.pack(fill="x", padx=35)

        cac_truong = [
            ("Mã sinh viên", "ma_sv"),
            ("Họ tên", "ho_ten"),
            ("Lớp", "lop"),
            ("GPA", "gpa"),
            ("Điểm rèn luyện", "diem_ren_luyen")
        ]

        cac_o = {}

        for ten, key in cac_truong:
            tk.Label(
                khung,
                text=ten,
                bg="white",
                fg="#334155",
                font=("Arial", 10, "bold")
            ).pack(anchor="w", pady=(7, 2))

            o = tk.Entry(
                khung,
                font=("Arial", 11),
                relief="solid",
                bd=1
            )
            o.pack(fill="x", ipady=6)

            if sv:
                o.insert(0, str(getattr(sv, key)))

            if sv and key == "ma_sv":
                o.config(state="disabled")

            cac_o[key] = o

        def luu():
            ma = cac_o["ma_sv"].get().strip()
            ten = cac_o["ho_ten"].get().strip()
            lop = cac_o["lop"].get().strip()
            gpa = cac_o["gpa"].get().strip()
            diem = cac_o["diem_ren_luyen"].get().strip()

            if not all([ma, ten, lop, gpa, diem]):
                messagebox.showwarning(
                    "Thông báo",
                    "Vui lòng nhập đầy đủ thông tin!",
                    parent=cua_so
                )
                return

            try:
                gpa = float(gpa)
                diem = float(diem)

                if not 0 <= gpa <= 4:
                    raise ValueError("GPA phải từ 0 đến 4!")

                if not 0 <= diem <= 100:
                    raise ValueError(
                        "Điểm rèn luyện phải từ 0 đến 100!"
                    )

            except ValueError as loi:
                messagebox.showerror(
                    "Lỗi dữ liệu",
                    str(loi),
                    parent=cua_so
                )
                return

            if sv:
                sv.ho_ten = ten
                sv.lop = lop
                sv.gpa = gpa
                sv.diem_ren_luyen = diem
                self.ql_sv.luu_du_lieu()

            else:
                sinh_vien_moi = SinhVien(
                    ma, ten, lop, gpa, diem
                )

                if not self.ql_sv.them_sinh_vien(sinh_vien_moi):
                    messagebox.showerror(
                        "Lỗi",
                        "Mã sinh viên đã tồn tại!",
                        parent=cua_so
                    )
                    return

            self.hien_thi_sinh_vien()
            cua_so.destroy()

            messagebox.showinfo(
                "Thành công",
                "Đã lưu thông tin sinh viên!"
            )

        self.tao_nut(
            cua_so,
            "LƯU THÔNG TIN",
            luu,
            self.mau_xanh
        ).pack(pady=25)

    # ================= QUAN LY HOC BONG =================

    def trang_hoc_bong(self):
        self.xoa_noi_dung()
        self.tao_tieu_de(
            "QUẢN LÝ HỌC BỔNG",
            "Quản lý danh sách và điều kiện nhận học bổng"
        )

        khung_tim = tk.Frame(self.content, bg=self.mau_nen)
        khung_tim.pack(fill="x", padx=30, pady=10)

        tk.Label(
            khung_tim,
            text="Tìm kiếm:",
            bg=self.mau_nen,
            fg=self.mau_chu,
            font=("Arial", 10, "bold")
        ).pack(side="left")

        self.o_tim_hoc_bong = tk.Entry(
            khung_tim,
            font=("Arial", 11),
            width=30,
            relief="solid",
            bd=1
        )
        self.o_tim_hoc_bong.pack(side="left", padx=10, ipady=7)

        self.tao_nut(
            khung_tim,
            "Tìm kiếm",
            self.tim_kiem_hoc_bong
        ).pack(side="left", padx=4)

        self.tao_nut(
            khung_tim,
            "Làm mới",
            self.hien_thi_hoc_bong,
            self.mau_xam
        ).pack(side="left", padx=4)

        khung_nut = tk.Frame(self.content, bg=self.mau_nen)
        khung_nut.pack(fill="x", padx=30, pady=8)

        self.tao_nut(
            khung_nut,
            "+ Thêm học bổng",
            self.them_hoc_bong,
            self.mau_xanh_la
        ).pack(side="left", padx=4)

        self.tao_nut(
            khung_nut,
            "Sửa học bổng",
            self.sua_hoc_bong,
            self.mau_cam
        ).pack(side="left", padx=4)

        self.tao_nut(
            khung_nut,
            "Xóa học bổng",
            self.xoa_hoc_bong,
            self.mau_do
        ).pack(side="left", padx=4)

        self.bang_hoc_bong = self.tao_bang(
            self.content,
            ("ma", "ten", "gia_tri", "gpa", "diem"),
            (
                "Mã học bổng",
                "Tên học bổng",
                "Giá trị (VNĐ)",
                "GPA tối thiểu",
                "Điểm rèn luyện tối thiểu"
            ),
            (130, 230, 160, 130, 190)
        )

        self.hien_thi_hoc_bong()

    def hien_thi_hoc_bong(self):
        for item in self.bang_hoc_bong.get_children():
            self.bang_hoc_bong.delete(item)

        for hb in self.ql_hb.danh_sach:
            self.bang_hoc_bong.insert(
                "",
                "end",
                iid=hb.ma_hoc_bong,
                values=(
                    hb.ma_hoc_bong,
                    hb.ten_hoc_bong,
                    f"{hb.gia_tri:,.0f}",
                    hb.gpa_toi_thieu,
                    hb.diem_ren_luyen_toi_thieu
                )
            )

    def tim_kiem_hoc_bong(self):
        tu_khoa = self.o_tim_hoc_bong.get().strip().lower()

        for item in self.bang_hoc_bong.get_children():
            self.bang_hoc_bong.delete(item)

        for hb in self.ql_hb.danh_sach:
            if (
                tu_khoa in hb.ma_hoc_bong.lower()
                or tu_khoa in hb.ten_hoc_bong.lower()
            ):
                self.bang_hoc_bong.insert(
                    "",
                    "end",
                    iid=hb.ma_hoc_bong,
                    values=(
                        hb.ma_hoc_bong,
                        hb.ten_hoc_bong,
                        f"{hb.gia_tri:,.0f}",
                        hb.gpa_toi_thieu,
                        hb.diem_ren_luyen_toi_thieu
                    )
                )

    def them_hoc_bong(self):
        self.mo_form_hoc_bong()

    def sua_hoc_bong(self):
        lua_chon = self.bang_hoc_bong.selection()

        if not lua_chon:
            messagebox.showwarning(
                "Thông báo",
                "Vui lòng chọn học bổng cần sửa!"
            )
            return

        ma = self.bang_hoc_bong.item(
            lua_chon[0], "values"
        )[0]

        hb = self.ql_hb.tim_hoc_bong(ma)

        if hb:
            self.mo_form_hoc_bong(hb)

    def xoa_hoc_bong(self):
        lua_chon = self.bang_hoc_bong.selection()

        if not lua_chon:
            messagebox.showwarning(
                "Thông báo",
                "Vui lòng chọn học bổng cần xóa!"
            )
            return

        ma = self.bang_hoc_bong.item(
            lua_chon[0], "values"
        )[0]

        # Không xóa học bổng đã có hồ sơ
        for hs in self.ql_xet.danh_sach:
            if hs.ma_hoc_bong == ma:
                messagebox.showwarning(
                    "Không thể xóa",
                    "Học bổng này đã có hồ sơ đăng ký.\n"
                    "Không thể xóa để tránh mất liên kết dữ liệu."
                )
                return

        if messagebox.askyesno(
            "Xác nhận",
            "Bạn có chắc chắn muốn xóa học bổng này?"
        ):
            if self.ql_hb.xoa_hoc_bong(ma):
                self.hien_thi_hoc_bong()
                messagebox.showinfo(
                    "Thành công",
                    "Đã xóa học bổng!"
                )

    def mo_form_hoc_bong(self, hb=None):
        cua_so = tk.Toplevel(self.root)
        cua_so.title("Sửa học bổng" if hb else "Thêm học bổng")
        cua_so.geometry("450x500")
        cua_so.configure(bg="white")
        cua_so.resizable(False, False)
        cua_so.transient(self.root)
        cua_so.grab_set()

        tk.Label(
            cua_so,
            text="THÔNG TIN HỌC BỔNG",
            bg="white",
            fg=self.mau_chu,
            font=("Arial", 17, "bold")
        ).pack(pady=20)

        khung = tk.Frame(cua_so, bg="white")
        khung.pack(fill="x", padx=35)

        cac_truong = [
            ("Mã học bổng", "ma_hoc_bong"),
            ("Tên học bổng", "ten_hoc_bong"),
            ("Giá trị học bổng (VNĐ)", "gia_tri"),
            ("GPA tối thiểu", "gpa_toi_thieu"),
            ("Điểm rèn luyện tối thiểu", "diem_ren_luyen_toi_thieu")
        ]

        cac_o = {}

        for ten, key in cac_truong:
            tk.Label(
                khung,
                text=ten,
                bg="white",
                fg="#334155",
                font=("Arial", 10, "bold")
            ).pack(anchor="w", pady=(7, 2))

            o = tk.Entry(
                khung,
                font=("Arial", 11),
                relief="solid",
                bd=1
            )
            o.pack(fill="x", ipady=6)

            if hb:
                o.insert(0, str(getattr(hb, key)))

            if hb and key == "ma_hoc_bong":
                o.config(state="disabled")

            cac_o[key] = o

        def luu():
            ma = cac_o["ma_hoc_bong"].get().strip()
            ten = cac_o["ten_hoc_bong"].get().strip()
            gia_tri = cac_o["gia_tri"].get().strip()
            gpa = cac_o["gpa_toi_thieu"].get().strip()
            diem = cac_o["diem_ren_luyen_toi_thieu"].get().strip()

            if not all([ma, ten, gia_tri, gpa, diem]):
                messagebox.showwarning(
                    "Thông báo",
                    "Vui lòng nhập đầy đủ thông tin!",
                    parent=cua_so
                )
                return

            try:
                gia_tri = float(gia_tri)
                gpa = float(gpa)
                diem = float(diem)

                if gia_tri <= 0:
                    raise ValueError(
                        "Giá trị học bổng phải lớn hơn 0!"
                    )

                if not 0 <= gpa <= 4:
                    raise ValueError("GPA phải từ 0 đến 4!")

                if not 0 <= diem <= 100:
                    raise ValueError(
                        "Điểm rèn luyện phải từ 0 đến 100!"
                    )

            except ValueError as loi:
                messagebox.showerror(
                    "Lỗi dữ liệu",
                    str(loi),
                    parent=cua_so
                )
                return

            if hb:
                hb.ten_hoc_bong = ten
                hb.gia_tri = gia_tri
                hb.gpa_toi_thieu = gpa
                hb.diem_ren_luyen_toi_thieu = diem
                self.ql_hb.luu_du_lieu()

            else:
                hoc_bong_moi = HocBong(
                    ma, ten, gia_tri, gpa, diem
                )

                if not self.ql_hb.them_hoc_bong(hoc_bong_moi):
                    messagebox.showerror(
                        "Lỗi",
                        "Mã học bổng đã tồn tại!",
                        parent=cua_so
                    )
                    return

            self.hien_thi_hoc_bong()
            cua_so.destroy()

            messagebox.showinfo(
                "Thành công",
                "Đã lưu thông tin học bổng!"
            )

        self.tao_nut(
            cua_so,
            "LƯU THÔNG TIN",
            luu,
            self.mau_xanh
        ).pack(pady=25)

    # ================= DANG KY HOC BONG =================

    def trang_dang_ky(self):
        self.xoa_noi_dung()
        self.tao_tieu_de(
            "ĐĂNG KÝ HỌC BỔNG",
            "Tạo và theo dõi hồ sơ đăng ký học bổng của sinh viên"
        )

        khung = tk.Frame(self.content, bg=self.mau_nen)
        khung.pack(fill="x", padx=30, pady=10)

        self.tao_nut(
            khung,
            "+ Đăng ký học bổng",
            self.mo_form_dang_ky,
            self.mau_xanh_la
        ).pack(side="left")

        self.bang_dang_ky = self.tao_bang(
            self.content,
            ("ma", "sinh_vien", "hoc_bong",
             "gpa", "diem", "trang_thai"),
            (
                "Mã hồ sơ",
                "Mã sinh viên",
                "Mã học bổng",
                "GPA",
                "Điểm rèn luyện",
                "Trạng thái"
            ),
            (120, 150, 150, 100, 150, 160)
        )

        self.hien_thi_ho_so_dang_ky()

    def hien_thi_ho_so_dang_ky(self):
        for item in self.bang_dang_ky.get_children():
            self.bang_dang_ky.delete(item)

        for hs in self.ql_xet.danh_sach:
            if hs.trang_thai == "Đã duyệt":
                tag = "duyet"
            elif hs.trang_thai == "Từ chối":
                tag = "tu_choi"
            else:
                tag = "cho"

            self.bang_dang_ky.insert(
                "",
                "end",
                values=(
                    hs.ma_ho_so,
                    hs.ma_sv,
                    hs.ma_hoc_bong,
                    hs.gpa,
                    hs.diem_ren_luyen,
                    hs.trang_thai
                ),
                tags=(tag,)
            )

    def mo_form_dang_ky(self):
        if not self.ql_sv.danh_sach:
            messagebox.showwarning(
                "Thông báo",
                "Chưa có sinh viên. Vui lòng thêm sinh viên trước!"
            )
            return

        if not self.ql_hb.danh_sach:
            messagebox.showwarning(
                "Thông báo",
                "Chưa có học bổng. Vui lòng thêm học bổng trước!"
            )
            return

        cua_so = tk.Toplevel(self.root)
        cua_so.title("ĐĂNG KÝ HỌC BỔNG")
        cua_so.geometry("520x570")
        cua_so.configure(bg="white")
        cua_so.resizable(False, False)
        cua_so.transient(self.root)
        cua_so.grab_set()

        tk.Label(
            cua_so,
            text="ĐĂNG KÝ HỌC BỔNG",
            bg="white",
            fg=self.mau_chu,
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        khung = tk.Frame(cua_so, bg="white")
        khung.pack(fill="x", padx=35)

        # Tự động tạo mã hồ sơ
        danh_sach_ma = [
            int(hs.ma_ho_so[2:])
            for hs in self.ql_xet.danh_sach
            if hs.ma_ho_so.startswith("HS")
            and hs.ma_ho_so[2:].isdigit()
        ]

        ma_ho_so = "HS" + str(
            max(danh_sach_ma + [0]) + 1
        ).zfill(3)

        tk.Label(
            khung,
            text="Mã hồ sơ",
            bg="white",
            fg="#334155",
            font=("Arial", 10, "bold")
        ).pack(anchor="w")

        o_ma = tk.Entry(khung, font=("Arial", 11))
        o_ma.pack(fill="x", pady=6, ipady=5)
        o_ma.insert(0, ma_ho_so)
        o_ma.config(state="disabled")

        tk.Label(
            khung,
            text="Chọn sinh viên",
            bg="white",
            fg="#334155",
            font=("Arial", 10, "bold")
        ).pack(anchor="w", pady=(12, 3))

        danh_sach_sv = {
            f"{sv.ma_sv} - {sv.ho_ten}": sv
            for sv in self.ql_sv.danh_sach
        }

        o_sv = ttk.Combobox(
            khung,
            values=list(danh_sach_sv.keys()),
            state="readonly"
        )
        o_sv.pack(fill="x", ipady=5)

        tk.Label(
            khung,
            text="Chọn học bổng",
            bg="white",
            fg="#334155",
            font=("Arial", 10, "bold")
        ).pack(anchor="w", pady=(12, 3))

        danh_sach_hb = {
            f"{hb.ma_hoc_bong} - {hb.ten_hoc_bong}": hb
            for hb in self.ql_hb.danh_sach
        }

        o_hb = ttk.Combobox(
            khung,
            values=list(danh_sach_hb.keys()),
            state="readonly"
        )
        o_hb.pack(fill="x", ipady=5)

        thong_tin = tk.Label(
            khung,
            text="GPA: --       Điểm rèn luyện: --",
            bg="#EFF6FF",
            fg="#1D4ED8",
            font=("Arial", 11, "bold"),
            pady=12
        )
        thong_tin.pack(fill="x", pady=15)

        def cap_nhat(event=None):
            lua_chon = o_sv.get()

            if lua_chon in danh_sach_sv:
                sv = danh_sach_sv[lua_chon]
                thong_tin.config(
                    text=f"GPA: {sv.gpa}       "
                         f"Điểm rèn luyện: {sv.diem_ren_luyen}"
                )

        o_sv.bind("<<ComboboxSelected>>", cap_nhat)

        tk.Label(
            khung,
            text="Lý do đăng ký",
            bg="white",
            fg="#334155",
            font=("Arial", 10, "bold")
        ).pack(anchor="w")

        o_ly_do = tk.Text(
            khung,
            height=4,
            font=("Arial", 10),
            relief="solid",
            bd=1
        )
        o_ly_do.pack(fill="x", pady=6)

        def luu_ho_so():
            lua_chon_sv = o_sv.get()
            lua_chon_hb = o_hb.get()
            ly_do = o_ly_do.get("1.0", "end").strip()

            if not lua_chon_sv or not lua_chon_hb or not ly_do:
                messagebox.showwarning(
                    "Thông báo",
                    "Vui lòng nhập đầy đủ thông tin!",
                    parent=cua_so
                )
                return

            sv = danh_sach_sv[lua_chon_sv]
            hb = danh_sach_hb[lua_chon_hb]

            for hs in self.ql_xet.danh_sach:
                if (
                    hs.ma_sv == sv.ma_sv
                    and hs.ma_hoc_bong == hb.ma_hoc_bong
                ):
                    messagebox.showwarning(
                        "Thông báo",
                        "Sinh viên đã đăng ký học bổng này!",
                        parent=cua_so
                    )
                    return

            ho_so = HoSoHocBong(
                ma_ho_so,
                sv.ma_sv,
                hb.ma_hoc_bong,
                sv.gpa,
                sv.diem_ren_luyen,
                ly_do
            )

            if self.ql_xet.tao_ho_so(ho_so):
                cua_so.destroy()
                self.hien_thi_ho_so_dang_ky()

                messagebox.showinfo(
                    "Thành công",
                    "Đăng ký học bổng thành công!"
                )

        self.tao_nut(
            cua_so,
            "XÁC NHẬN ĐĂNG KÝ",
            luu_ho_so,
            self.mau_xanh_la
        ).pack(pady=18)

    # ================= XET DUYET =================

    def trang_xet_duyet(self):
        self.xoa_noi_dung()
        self.tao_tieu_de(
            "XÉT DUYỆT HỌC BỔNG",
            "Kiểm tra điều kiện và xử lý hồ sơ đăng ký"
        )

        khung = tk.Frame(self.content, bg=self.mau_nen)
        khung.pack(fill="x", padx=30, pady=10)

        self.tao_nut(
            khung,
            "✓ Duyệt hồ sơ",
            self.duyet_ho_so,
            self.mau_xanh_la
        ).pack(side="left", padx=4)

        self.tao_nut(
            khung,
            "✕ Từ chối hồ sơ",
            self.tu_choi_ho_so,
            self.mau_do
        ).pack(side="left", padx=4)

        self.tao_nut(
            khung,
            "Làm mới",
            self.hien_thi_ho_so_xet_duyet,
            self.mau_xam
        ).pack(side="left", padx=4)

        self.bang_xet_duyet = self.tao_bang(
            self.content,
            (
                "ma", "sinh_vien", "hoc_bong",
                "gpa", "diem", "trang_thai"
            ),
            (
                "Mã hồ sơ",
                "Mã sinh viên",
                "Mã học bổng",
                "GPA",
                "Điểm rèn luyện",
                "Trạng thái"
            ),
            (120, 150, 150, 100, 150, 160)
        )

        self.hien_thi_ho_so_xet_duyet()

    def hien_thi_ho_so_xet_duyet(self):
        for item in self.bang_xet_duyet.get_children():
            self.bang_xet_duyet.delete(item)

        for hs in self.ql_xet.danh_sach:
            if hs.trang_thai == "Đã duyệt":
                tag = "duyet"
            elif hs.trang_thai == "Từ chối":
                tag = "tu_choi"
            else:
                tag = "cho"

            self.bang_xet_duyet.insert(
                "",
                "end",
                values=(
                    hs.ma_ho_so,
                    hs.ma_sv,
                    hs.ma_hoc_bong,
                    hs.gpa,
                    hs.diem_ren_luyen,
                    hs.trang_thai
                ),
                tags=(tag,)
            )

    def lay_ho_so_duoc_chon(self):
        lua_chon = self.bang_xet_duyet.selection()

        if not lua_chon:
            messagebox.showwarning(
                "Thông báo",
                "Vui lòng chọn hồ sơ cần xét duyệt!"
            )
            return None

        ma = self.bang_xet_duyet.item(
            lua_chon[0], "values"
        )[0]

        return self.ql_xet.tim_ho_so(ma)

    def duyet_ho_so(self):
        hs = self.lay_ho_so_duoc_chon()

        if hs is None:
            return

        if hs.trang_thai != "Chờ xét duyệt":
            messagebox.showwarning(
                "Thông báo",
                "Hồ sơ này đã được xử lý!"
            )
            return

        hb = self.ql_hb.tim_hoc_bong(hs.ma_hoc_bong)

        if hb is None:
            messagebox.showerror(
                "Lỗi",
                "Không tìm thấy thông tin học bổng!"
            )
            return

        xac_nhan = messagebox.askyesno(
            "Xác nhận xét duyệt",
            f"Mã hồ sơ: {hs.ma_ho_so}\n"
            f"Mã sinh viên: {hs.ma_sv}\n"
            f"GPA: {hs.gpa}\n"
            f"Điểm rèn luyện: {hs.diem_ren_luyen}\n\n"
            "Bạn có chắc chắn muốn xét duyệt hồ sơ này?"
        )

        if xac_nhan:
            if self.ql_xet.xet_duyet(hs.ma_ho_so, hb):
                self.hien_thi_ho_so_xet_duyet()

                if hs.trang_thai == "Đã duyệt":
                    messagebox.showinfo(
                        "Kết quả",
                        "Hồ sơ đã được duyệt!"
                    )
                else:
                    messagebox.showwarning(
                        "Kết quả",
                        "Hồ sơ không đủ điều kiện và đã bị từ chối."
                    )

    def tu_choi_ho_so(self):
        hs = self.lay_ho_so_duoc_chon()

        if hs is None:
            return

        if hs.trang_thai != "Chờ xét duyệt":
            messagebox.showwarning(
                "Thông báo",
                "Hồ sơ này đã được xử lý!"
            )
            return

        if messagebox.askyesno(
            "Xác nhận",
            "Bạn có chắc chắn muốn từ chối hồ sơ này?"
        ):
            hs.trang_thai = "Từ chối"
            hs.ghi_chu = "Hồ sơ bị từ chối bởi người xét duyệt."

            self.ql_xet.luu_du_lieu()
            self.hien_thi_ho_so_xet_duyet()

            messagebox.showinfo(
                "Thành công",
                "Đã từ chối hồ sơ!"
            )

    # ================= THONG KE =================

    def trang_thong_ke(self):
        self.xoa_noi_dung()
        self.tao_tieu_de(
            "THỐNG KÊ HỌC BỔNG",
            "Báo cáo tổng hợp tình hình đăng ký và xét duyệt"
        )

        thong_ke = ThongKe()
        thong_ke.tinh_thong_ke(
            self.ql_xet.danh_sach,
            self.ql_hb.danh_sach
        )

        khung = tk.Frame(self.content, bg=self.mau_nen)
        khung.pack(fill="x", padx=22, pady=15)

        self.tao_the(
            khung,
            "TỔNG HỒ SƠ",
            thong_ke.tong_ho_so,
            self.mau_xanh
        )

        self.tao_the(
            khung,
            "ĐÃ DUYỆT",
            thong_ke.so_ho_so_duoc_duyet,
            self.mau_xanh_la
        )

        self.tao_the(
            khung,
            "TỪ CHỐI",
            thong_ke.so_ho_so_tu_choi,
            self.mau_do
        )

        self.tao_the(
            khung,
            "CHỜ XÉT DUYỆT",
            thong_ke.so_ho_so_cho_duyet,
            self.mau_cam
        )

        # Tổng giá trị học bổng
        khung_gia_tri = tk.Frame(
            self.content,
            bg="white",
            padx=25,
            pady=25
        )
        khung_gia_tri.pack(fill="x", padx=30, pady=15)

        tk.Label(
            khung_gia_tri,
            text="TỔNG GIÁ TRỊ HỌC BỔNG ĐÃ ĐƯỢC DUYỆT",
            bg="white",
            fg=self.mau_xam,
            font=("Arial", 11, "bold")
        ).pack(anchor="w")

        tk.Label(
            khung_gia_tri,
            text=f"{thong_ke.tong_gia_tri_hoc_bong:,.0f} VNĐ",
            bg="white",
            fg=self.mau_xanh_la,
            font=("Arial", 27, "bold")
        ).pack(anchor="w", pady=12)

        # Báo cáo chi tiết
        khung_chi_tiet = tk.Frame(
            self.content,
            bg="white",
            padx=25,
            pady=20
        )
        khung_chi_tiet.pack(fill="x", padx=30, pady=10)

        tk.Label(
            khung_chi_tiet,
            text="BÁO CÁO CHI TIẾT",
            bg="white",
            fg=self.mau_chu,
            font=("Arial", 14, "bold")
        ).pack(anchor="w", pady=(0, 15))

        noi_dung = [
            ("Tổng số hồ sơ đăng ký", thong_ke.tong_ho_so),
            ("Số hồ sơ được duyệt", thong_ke.so_ho_so_duoc_duyet),
            ("Số hồ sơ bị từ chối", thong_ke.so_ho_so_tu_choi),
            ("Số hồ sơ đang chờ", thong_ke.so_ho_so_cho_duyet),
            ("Tổng số sinh viên", len(self.ql_sv.danh_sach)),
            ("Tổng số học bổng", len(self.ql_hb.danh_sach))
        ]

        for ten, gia_tri in noi_dung:
            dong = tk.Frame(khung_chi_tiet, bg="white")
            dong.pack(fill="x", pady=5)

            tk.Label(
                dong,
                text=ten,
                bg="white",
                fg="#475569",
                font=("Arial", 10),
                anchor="w"
            ).pack(side="left")

            tk.Label(
                dong,
                text=str(gia_tri),
                bg="white",
                fg=self.mau_chu,
                font=("Arial", 10, "bold")
            ).pack(side="right")

        self.tao_nut(
            self.content,
            "LÀM MỚI THỐNG KÊ",
            self.trang_thong_ke,
            self.mau_xanh
        ).pack(anchor="w", padx=30, pady=15)
