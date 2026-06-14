import logging


# =========================
# LOGGING CONFIG
# =========================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# =========================
# CUSTOM EXCEPTIONS
# =========================
class ItemNotFoundError(Exception):
    """Raised when drink code not found in menu."""
    pass


class InvalidQuantityError(Exception):
    """Raised when quantity <= 0."""
    pass


# =========================
# DATA
# =========================
DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

current_order = []


# =========================
# MENU DISPLAY
# =========================
def display_menu():
    """Show drink menu."""
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for code, item in DRINK_MENU.items():
        print(f"[{code}] - {item['name']} - {item['price']:,} VNĐ")


# =========================
# ADD TO ORDER
# =========================
def add_to_order(drink_code, quantity):
    """
    Add drink to current order list.
    Raises:
        ItemNotFoundError
        InvalidQuantityError
        ValueError
    """
    drink_code = drink_code.strip().upper()

    if drink_code not in DRINK_MENU:
        logging.warning(f"ItemNotFoundError - Code: {drink_code}")
        raise ItemNotFoundError()

    quantity = int(quantity)

    if quantity <= 0:
        logging.warning(
            f"InvalidQuantityError - Quantity: {quantity}"
        )
        raise InvalidQuantityError()

    current_order.append({
        "code": drink_code,
        "quantity": quantity
    })

    logging.info(f"Added {quantity} of {drink_code} to order")

    print(
        f"Đã thêm {quantity} x "
        f"{DRINK_MENU[drink_code]['name']} vào giỏ hàng."
    )


# =========================
# CALCULATE TOTAL
# =========================
def calculate_total(order):
    """Calculate total price of order."""
    total = 0

    for item in order:
        code = item["code"]
        qty = item["quantity"]
        price = DRINK_MENU[code]["price"]
        total += price * qty

    return total


# =========================
# VIEW ORDER
# =========================
def view_order():
    """Display cart and total."""
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print("Mã SP | Tên đồ uống       | Đơn giá | SL | Thành tiền")
    print("-" * 60)

    total = 0

    for item in current_order:
        code = item["code"]
        qty = item["quantity"]
        name = DRINK_MENU[code]["name"]
        price = DRINK_MENU[code]["price"]
        subtotal = price * qty
        total += subtotal

        print(
            f"{code:<5} | {name:<17} | "
            f"{price:<7,} | {qty:<2} | {subtotal:,} VNĐ"
        )

    print("-" * 60)
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")


# =========================
# CHECKOUT
# =========================
def checkout():
    """Handle payment and clear cart."""
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    total = calculate_total(current_order)

    print("\n--- THANH TOÁN ---")
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")

    confirm = input(f"Xác nhận thanh toán {total:,} VNĐ? (y/n): ")

    if confirm.lower() == "y":
        logging.info("Checkout successful")
        print("Thanh toán thành công.")
        current_order.clear()

    elif confirm.lower() == "n":
        print("Đã hủy thao tác thanh toán.")

    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")


# =========================
# MAIN MENU
# =========================
def main():
    """Main program loop."""
    while True:
        print("\n========== HIGHLANDS MINI POS ==========")
        print("1. Xem thực đơn")
        print("2. Thêm món vào giỏ")
        print("3. Xem giỏ hàng & Tính tổng tiền")
        print("4. Thanh toán & Xóa giỏ hàng")
        print("5. Thoát")
        print("========================================")

        choice = input("Chọn chức năng (1-5): ")

        match choice:
            case "1":
                display_menu()

            case "2":
                print("\n--- THÊM MÓN VÀO GIỎ ---")

                try:
                    code = input("Nhập mã đồ uống: ")
                    qty = input("Nhập số lượng: ")
                    add_to_order(code, qty)

                except ValueError:
                    logging.error(
                        "ValueError - Invalid quantity input"
                    )
                    print("Vui lòng nhập số lượng là một số nguyên!")

                except ItemNotFoundError:
                    print(
                        "Mã đồ uống không hợp lệ, "
                        "vui lòng kiểm tra lại thực đơn!"
                    )

                except InvalidQuantityError:
                    print("Số lượng phải lớn hơn 0!")

            case "3":
                view_order()

            case "4":
                checkout()

            case "5":
                logging.info(
                    "Cashier logged out. System shutdown."
                )
                print("Đã thoát ca làm việc. Hẹn gặp lại!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()