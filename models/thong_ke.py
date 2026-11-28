class ThongKe:
    def __init__(self):
        self.tong_ho_so = 0
        self.so_ho_so_duoc_duyet = 0
        self.so_ho_so_tu_choi = 0
        self.so_ho_so_cho_duyet = 0
        self.tong_gia_tri_hoc_bong = 0

    # Tính thống kê hồ sơ học bổng
    def tinh_thong_ke(self, danh_sach_ho_so, danh_sach_hoc_bong):
        self.tong_ho_so = len(danh_sach_ho_so)
        self.so_ho_so_duoc_duyet = 0
        self.so_ho_so_tu_choi = 0
        self.so_ho_so_cho_duyet = 0
        self.tong_gia_tri_hoc_bong = 0

        for hs in danh_sach_ho_so:
            if hs.trang_thai == "Đã duyệt":
                self.so_ho_so_duoc_duyet += 1

                for hb in danh_sach_hoc_bong:
                    if hb.ma_hoc_bong == hs.ma_hoc_bong:
                        self.tong_gia_tri_hoc_bong += hb.gia_tri
                        break

            elif hs.trang_thai == "Từ chối":
                self.so_ho_so_tu_choi += 1

            else:
                self.so_ho_so_cho_duyet += 1

    # Hiển thị kết quả thống kê
    def hien_thi(self):
        print("\n========== THỐNG KÊ HỌC BỔNG ==========")
        print("Tổng số hồ sơ:", self.tong_ho_so)
        print("Số hồ sơ được duyệt:", self.so_ho_so_duoc_duyet)
        print("Số hồ sơ bị từ chối:", self.so_ho_so_tu_choi)
        print("Số hồ sơ chờ xét duyệt:", self.so_ho_so_cho_duyet)
        print("Tổng giá trị học bổng đã duyệt:",
              self.tong_gia_tri_hoc_bong)
        print("=======================================")