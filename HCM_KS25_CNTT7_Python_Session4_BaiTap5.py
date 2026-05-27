i = 1; total = 0; count_big_bill=0
while True:
    cus_bill = int(input(f"Khách hàng {i} - Nhập vào giá trị hóa đơn: "))
    total = total + cus_bill
    if( cus_bill >= 1000000 ):
        count_big_bill +=1
    continue_choose = input("Có muốn nhập tiếp không? (C/K): ")
    if (continue_choose.lower() == "k" ):
        print("Thoát....")
        break
    i+=1

print("\nBáo cáo")
print(f"Tổng hóa đơn đã xử lý: {i} hóa đơn")
print(f"TỔng doanh thu ngày hôm nay: {total} VND")
print(f"Tổng hóa đơn lớn hơn 1 triệu: {count_big_bill} hóa đơn")
print(f"Tỉ lệ hoa đơn lớn đạt: {(count_big_bill/i)*100}% trên tổng số đơn hàng")