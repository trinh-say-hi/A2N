import sys
from my_big_number import MyBigNumber


def main():


    if len(sys.argv) == 3:
        so_1 = sys.argv[1]
        so_2 = sys.argv[2]

 
    else:
        so_1 = input("Nhap so thu nhat: ").strip()
        so_2 = input("Nhap so thu hai : ").strip()

    # Goi ham tinh toan tu lop MyBigNumber
    ket_qua = MyBigNumber.sum(so_1, so_2)

    print()
    print("==> KET QUA:", so_1, "+", so_2, "=", ket_qua)


main()
