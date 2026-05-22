laptop_stock = 0
phone_stock = 0
tablet_stock = 0

while True:
    print("\n1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh cáo hàng tồn kho thấp")
    print("5. Thoát chương trình")

    choice = int(input("Nhập lựa chọn của cưng: "))

    match choice:
        case 1:
            print(f"\nLaptop({laptop_stock}): ", end="")
            for i in range(laptop_stock):
                print("*", end="")

            print(f"\nĐiện thoại({phone_stock}): ", end="")
            for i in range(phone_stock):
                print("*", end="")

            print(f"\nMáy tính bảng({tablet_stock}): ", end="")
            for i in range(tablet_stock):
                print("*", end="")
            print()

        case 2:
            print("\n1. Laptop")
            print("2. Phone")
            print("3. Tablet")
            product = int(input("Chọn mặt hàng cần nhập: "))

            match product:
                case 1:
                    while True:
                        laptop_input = int(input("Nhập số lượng cần nhập thêm: "))
                        if laptop_input < 0:
                            print("Số lượng không hợp lệ, vui lòng nhập lại!")
                        else:
                            laptop_stock+=laptop_input
                            print(f"Đã nhập thêm {laptop_input} mặt hàng Laptop")
                            break

                case 2:
                    while True:
                        phone_input = int(input("Nhập số lượng cần nhập thêm: "))
                        if phone_input < 0:
                            print("Số lượng không hợp lệ, vui lòng nhập lại!")
                        else:
                            phone_stock+=phone_input
                            print(f"Đã nhập thêm {phone_input} mặt hàng Điện thoại")
                            break

                case 3:
                    while True:
                        tablet_input = int(input("Nhập số lượng cần nhập thêm: "))
                        if tablet_input < 0:
                            print("Số lượng không hợp lệ, vui lòng nhập lại!")
                        else:
                            tablet_stock+=tablet_input
                            print(f"Đã nhập thêm {tablet_input} mặt hàng Máy tính bảng")
                            break
                case _:
                    print("Ko có mặt hàng này")

        case 3:
            print("\n1. Laptop")
            print("2. Phone")
            print("3. Tablet")
            product = int(input("Chọn mặt hàng cần xuất: "))

            match product:
                case 1:
                    while True:
                        laptop_input = int(input("Nhập số lượng cần xuất: "))
                        if laptop_input < 0:
                            print("Số lượng không hợp lệ, vui lòng nhập lại!")
                        elif laptop_input > laptop_stock:
                            print("Ko đủ số lượng")
                            break
                        else:
                            laptop_stock-=laptop_input
                            print(f"Đã xuất {laptop_input} mặt hàng Laptop")
                            break

                case 2:
                    while True:
                        phone_input = int(input("Nhập số lượng cần xuất: "))
                        if phone_input < 0:
                            print("Số lượng không hợp lệ, vui lòng nhập lại!")
                        elif phone_input > phone_stock:
                            print("Ko đủ số lượng")
                            break
                        else:
                            phone_stock-=phone_input
                            print(f"Đã xuất {phone_input} mặt hàng Điện thoại")
                            break

                case 3:
                    while True:
                        tablet_input = int(input("Nhập số lượng cần xuất: "))
                        if tablet_input < 0:
                            print("Số lượng không hợp lệ, vui lòng nhập lại!")
                        elif tablet_input > tablet_stock:
                            print("Ko đủ số lượng")
                            break
                        else:
                            tablet_stock-=tablet_input
                            print(f"Đã xuất {tablet_input} mặt hàng Máy tính bảng")
                            break
                case _:
                    print("Ko có mặt hàng này")

        case 4:
            if laptop_stock < 10:
                print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop_stock} sản phẩm)")
            if phone_stock < 10:
                print(f"[CẢNH BÁO] Mặt hàng Điện thoại sắp hết (Chỉ còn {phone_stock} sản phẩm)")
            if tablet_stock < 10:
                print(f"[CẢNH BÁO] Mặt hàng Máy tính bảng sắp hết (Chỉ còn {tablet_stock} sản phẩm)")
            if laptop_stock > 10 and phone_stock > 10 and tablet_stock > 10:
                print("Ko có mặt hàng nào đang ở mức cảnh báo")

        case 5:
            print("Thoát chương trình")
            break
                
        case _:
            print(f"Ko có lựa chọn {choice}")
