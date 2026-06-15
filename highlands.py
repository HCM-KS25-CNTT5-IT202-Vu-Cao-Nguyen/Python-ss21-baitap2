"""
Highlands Mini POS
CLI Application
"""

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DRINK_MENU = {
    "P1": {
        "name": "Phin Sữa Đá",
        "price": 35000
    },
    "F1": {
        "name": "Freeze Trà Xanh",
        "price": 55000
    },
    "T1": {
        "name": "Trà Sen Vàng",
        "price": 45000
    }
}

current_order = []


class ItemNotFoundError(Exception):
    """Drink code not found."""


class InvalidQuantityError(Exception):
    """Invalid quantity."""


def format_currency(amount):
    """
    Format VND currency.
    """
    return f"{amount:,}"


def display_menu():
    """
    Display main menu.
    """
    print("\n========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("========================================")


def view_menu():
    """
    Display drink menu.
    """
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")

    for code, info in DRINK_MENU.items():
        print(
            f"[{code}] - "
            f"{info['name']} - "
            f"{format_currency(info['price'])} VNĐ"
        )


def add_to_order(order, drink_code, quantity):
    """
    Add drink to order.

    Args:
        order (list)
        drink_code (str)
        quantity (int)

    Raises:
        ItemNotFoundError
        InvalidQuantityError
    """
    drink_code = drink_code.strip().upper()

    if drink_code not in DRINK_MENU:
        logging.warning(
            "ItemNotFoundError - Code: %s",
            drink_code
        )
        raise ItemNotFoundError

    if quantity <= 0:
        logging.warning(
            "InvalidQuantityError - Quantity: %s",
            quantity
        )
        raise InvalidQuantityError

    drink = DRINK_MENU[drink_code]

    order.append(
        {
            "code": drink_code,
            "name": drink["name"],
            "price": drink["price"],
            "quantity": quantity
        }
    )

    logging.info(
        "Added %s of %s to order",
        quantity,
        drink_code
    )

    return drink["name"]


def calculate_total(order):
    """
    Calculate order total.
    """
    total = 0

    for item in order:
        total += (
            item["price"] *
            item["quantity"]
        )

    return total


def view_order(order):
    """
    Display current order.
    """
    if not order:
        print(
            "\nGiỏ hàng trống, "
            "vui lòng chọn món (Chức năng 2)."
        )
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print(
        "Mã SP | Tên đồ uống          | "
        "Đơn giá  | Số lượng | Thành tiền"
    )
    print("-" * 64)

    for item in order:
        subtotal = (
            item["price"] *
            item["quantity"]
        )

        print(
            f"{item['code']:<5} | "
            f"{item['name']:<20} | "
            f"{format_currency(item['price']):<8} | "
            f"{item['quantity']:<8} | "
            f"{format_currency(subtotal)} VNĐ"
        )

    print("-" * 64)

    print(
        f"Tổng tiền cần thanh toán: "
        f"{format_currency(calculate_total(order))} VNĐ"
    )


def checkout(order):
    """
    Checkout order.
    """
    if not order:
        print(
            "\nGiỏ hàng trống, "
            "vui lòng chọn món (Chức năng 2)."
        )
        return

    total = calculate_total(order)

    print("\n--- THANH TOÁN ---")
    print(
        f"Tổng tiền cần thanh toán: "
        f"{format_currency(total)} VNĐ"
    )

    choice = input(
        f"Xác nhận thanh toán "
        f"{format_currency(total)} VNĐ? (y/n): "
    ).strip().lower()

    if choice == "y":
        print("Thanh toán thành công.")

        logging.info(
            "Checkout successful"
        )

        order.clear()

        print("Giỏ hàng đã được làm trống.")

    elif choice == "n":
        print(
            "Đã hủy thao tác thanh toán. "
            "Quay lại menu chính."
        )

    else:
        print(
            "Lựa chọn không hợp lệ. "
            "Thanh toán đã bị hủy."
        )


def main():
    """
    Main function.
    """
    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            view_menu()

        elif choice == "2":
            print("\n--- THÊM MÓN VÀO GIỎ ---")

            try:
                drink_code = input(
                    "Nhập mã đồ uống: "
                )

                quantity = int(
                    input(
                        "Nhập số lượng: "
                    )
                )

                drink_name = add_to_order(
                    current_order,
                    drink_code,
                    quantity
                )

                print(
                    f"Đã thêm {quantity} x "
                    f"{drink_name} "
                    f"vào giỏ hàng."
                )

            except ValueError:
                logging.error(
                    "ValueError - "
                    "Invalid quantity input"
                )

                print(
                    "Vui lòng nhập số lượng "
                    "là một số nguyên!"
                )

            except ItemNotFoundError:
                print(
                    "Mã đồ uống không hợp lệ, "
                    "vui lòng kiểm tra lại "
                    "thực đơn!"
                )

            except InvalidQuantityError:
                print(
                    "Số lượng phải lớn hơn 0!"
                )

        elif choice == "3":
            view_order(current_order)

        elif choice == "4":
            checkout(current_order)

        elif choice == "5":
            logging.info(
                "Cashier logged out. "
                "System shutdown."
            )

            print(
                "\nĐã thoát ca làm việc. "
                "Hẹn gặp lại!"
            )

            break

        else:
            print(
                "Lựa chọn không hợp lệ."
            )


if __name__ == "__main__":
    main()