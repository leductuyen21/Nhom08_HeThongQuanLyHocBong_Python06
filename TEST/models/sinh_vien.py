class SinhVien:
    def __init__(self, ma_sv, ho_ten, lop, gpa, diem_ren_luyen):
        self.ma_sv = ma_sv
        self.ho_ten = ho_ten
        self.lop = lop
        self.gpa = gpa
        self.diem_ren_luyen = diem_ren_luyen

    def gioi_thieu(self):
        print("Mã sinh viên:", self.ma_sv)
        print("Họ tên:", self.ho_ten)
        print("Lớp:", self.lop)
        print("GPA:", self.gpa)
        print("Điểm rèn luyện:", self.diem_ren_luyen)

    def to_dict(self):
        return {
            "ma_sv": self.ma_sv,
            "ho_ten": self.ho_ten,
            "lop": self.lop,
            "gpa": self.gpa,
            "diem_ren_luyen": self.diem_ren_luyen
        }

    @staticmethod
    def from_dict(data):
        return SinhVien(
            data["ma_sv"],
            data["ho_ten"],
            data["lop"],
            data["gpa"],
            data["diem_ren_luyen"]
        )