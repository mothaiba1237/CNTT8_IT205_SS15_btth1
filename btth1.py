inventory_stock = 100
total_revenue = 0.0


def add_stock(amount):

    global inventory_stock

    inventory_stock += amount

    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def process_sale(quantity):

    global inventory_stock

    if quantity > inventory_stock:
        print(
            f"Lỗi: Không đủ hàng trong kho. "
            f"Tồn kho hiện tại chỉ còn {inventory_stock}."
        )
        return False

    return True


def calculate_final_price(quantity, price):

    subtotal = quantity * price

    discount = 0

    if subtotal >= 1000:
        discount = subtotal * 0.10

    after_discount = subtotal - discount

    vat = after_discount * 0.08

    final_total = after_discount + vat

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price}")
    print(f"Tạm tính: ${subtotal}")

    if discount > 0:
        print(f"Giảm giá (10%): ${discount}")
    else:
        print("Giảm giá (10%): $0")

    print(f"Thuế VAT (8%): ${vat}")
    print(f"Tổng thanh toán: ${final_total}")

    return final_total


def print_report():

    global inventory_stock
    global total_revenue

    print("\n--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")
    print("--------------------------")


def main():
    global inventory_stock
    global total_revenue

    while True:
        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("--- NHẬP HÀNG ---")

            try:
                amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))

                if amount <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue

                add_stock(amount)

            except ValueError:
                print("Dữ liệu nhập vào phải là số.")

        elif choice == "2":
            print("--- BÁN HÀNG ---")

            try:
                quantity = int(input("Nhập số lượng mua: "))
                price = float(input("Nhập đơn giá ($): "))

                if quantity <= 0 or price <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue

                if not process_sale(quantity):
                    continue

                final_total = calculate_final_price(quantity, price)

                inventory_stock -= quantity
                total_revenue += final_total

                print("Đã bán thành công!")

            except ValueError:
                print("Dữ liệu nhập vào phải là số.")

        elif choice == "3":
            print_report()

        elif choice == "4":
            print("Lưu dữ liệu thành công.")
            print("Thoát chương trình!")
            break

        else:
            print("Lựa chọn không hợp lệ.")


main()