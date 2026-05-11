class MyBigNumber:

    @staticmethod
    def sum(stn1, stn2):

        print("==== Bat dau cong ====")
        print("So thu nhat:", stn1)
        print("So thu hai: ", stn2)

        
        i = len(stn1) - 1
        j = len(stn2) - 1

        
        so_nho = 0

        
        ket_qua = ""

        buoc = 1

      
        while i >= 0 or j >= 0:

            print("---- Buoc", buoc, "----")

           
            if i >= 0:
                chu_so_1 = int(stn1[i])
                print("  Lay chu so cua so 1 tai vi tri", i, ":", chu_so_1)
            else:
                chu_so_1 = 0
                print("  So 1 het chu so roi, lay 0")

          
            if j >= 0:
                chu_so_2 = int(stn2[j])
                print("  Lay chu so cua so 2 tai vi tri", j, ":", chu_so_2)
            else:
                chu_so_2 = 0
                print("  So 2 het chu so roi, lay 0")

       
            tong = chu_so_1 + chu_so_2 + so_nho
            print("  Tinh:", chu_so_1, "+", chu_so_2, "+ so_nho(", so_nho, ") =", tong)

            
            chu_so_ghi = tong % 10
            print("  Chu so ghi vao ket qua:", chu_so_ghi, "(lay", tong, "% 10 )")

         
            so_nho = tong // 10
            print("  So nho sang buoc sau  :", so_nho, "(lay", tong, "// 10 )")

          
            ket_qua = str(chu_so_ghi) + ket_qua
            print("  Ket qua tam thoi      :", ket_qua)

        
            i = i - 1
            j = j - 1

            buoc = buoc + 1

       
        if so_nho > 0:
            print("---- Con so nho:", so_nho, "-> ghep vao dau ket qua ----")
            ket_qua = str(so_nho) + ket_qua

        print("==== Ket qua cuoi:", stn1, "+", stn2, "=", ket_qua, "====")
        return ket_qua
