import logging 
from pos_logic import DRINK_MENU, current_order, InvalidQuantityError


logging.basicConfig(
    level=logging.INFO,
    encoding="utf-8",
    format='[%(asctime)s] - [%(levelname)s] - [%(message)s]'
)

# DRINK_MENU = {
# "P1": {"name": "Phin Sữa Đá", "price": 35000},
# "F1": {"name": "Freeze Trà Xanh", "price": 55000},
# "T1": {"name": "Trà Sen Vàng", "price": 45000}
# } 
# current_order = [] 
find_the_drink_by_id = lambda drink_dict, id_to_find: next((drink_dict[k] for k in drink_dict if(k == id_to_find)), None)
find_cart_by_id = lambda cart_list, id_to_add: next((i for i, value in enumerate(cart_list) if value["id"]  == id_to_add), -1)
calculate_total = lambda cart_list: sum(item["unit_price"] * item["quantity"] for item in cart_list)


def check_list_is_empty(drink_list):
    return True if (len(drink_list) == 0) else False

def display_drink_list(drink_list) -> None:
    if(check_list_is_empty(drink_list)):
        print("Chưa có sản phẩm !")
        return  
    print("--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for key, value in drink_list.items():
        print(f"[{key}] - {value["name"]} - {value["price"]:,} VND")
    print("---------------------------------")

def check_the_quantity(quantity) -> int | None:
    try:
        quantity = int(quantity)
        if(quantity < 0):
            logging.warning(f"InvalidQuantityError - Quantity: {quantity}")
            raise InvalidQuantityError(f"Quantity is Negitive: {quantity}")
    except ValueError:
        return None
    else:
        return quantity

def add_a_drink(drink_list, cart) -> None:
    print("--- THÊM MÓN VÀO GIỎ ---")
    while True:
        id_drink_to_add = input("Nhập mã đỗ uống: ").strip().upper()
        if(not id_drink_to_add):
            print("Mã đồ uống không được để trống !")
            continue 
        break 
    if(find_the_drink_by_id(drink_list, id_drink_to_add) is None):
        print("Mã đồ không hợp lệ, Vui lòng kiểm tra lại thực đơn !")
        logging.warning(f"ItemNotFoundError - Code: {id_drink_to_add}")
        return 
    find_dict = find_the_drink_by_id(drink_list, id_drink_to_add)
    while True:
        try:
            product_quantity = check_the_quantity(input("Nhập số lượng: "))
            if (product_quantity is None):
                print("Vui lòng nhập số lượng là số nguyên")
                logging.error("Invalid quantity input")
                continue
        except InvalidQuantityError as error:
            print("Số lượng phải lớn hơn 0 !")
            print("Error: ", error)
            continue 
        break 
    if(id_drink_to_add not in [item["id"] for item in cart]):     
        cart.append(
            {
                "id": id_drink_to_add,
                "name": find_dict["name"],
                "quantity": product_quantity,
                "unit_price": find_dict["price"]
            }
        )
    else:
        find_index = find_cart_by_id(cart, id_drink_to_add)
        new_quantity = cart[find_index]["quantity"] + product_quantity
        cart[find_index].update(
            {
                "quantity": new_quantity
            }
        )
    print(f"Đã thêm {product_quantity} X {find_dict["name"]} vào giỏ hàng")
    logging.info(f"Added {product_quantity} of {id_drink_to_add} to order.")
    
def show_cart(cart_list) -> None:
    if(check_list_is_empty(cart_list)):
        print("Giỏ hàng trống ! vui lòng (chọn chức năng 2)")
        return 
    print("--- GIỎ HÀNG HIỆN TẠI ---")
    print(f"{"MÃ SP":<10} | {"TÊN ĐỒ UỐNG":<25} | {"ĐƠN GIÁ":<15} | {"SỐ LƯỢNG":<10} | {"THÀNH TIỀN":<25}")
    print("-"*85)
    for value in cart_list:
        money_product = value["unit_price"] * value["quantity"]
        print(
            f"{value["id"]:<10} | "
            f"{value["name"]:<25} | "
            f"{value["unit_price"]:<15} | "
            f"{value["quantity"]:<10} | "
            f"{f"{money_product:,} VND":<25}"
            )
    print("-"*85)
    total_sum = calculate_total(cart_list)
    print(f"Tổng tiền cần thanh toán: {total_sum:,} VND")

def pay_product(cart_list) -> None:
    print("--- THANH TOÁN ---")
    total = calculate_total(cart_list)
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")
    while True:
        yes_or_no = input(f"Xác nhận thanh toán {total:,} VNĐ ? (y/n): ").strip().lower()
        if(not yes_or_no):
            print("Lựa chọn không được để trống !")
            continue 
        break 
    if(yes_or_no == "y"):
        print("Thanh toán thành công !")
        cart_list.clear()
        logging.info("Checkout successful")
        print("Giỏ hàng đã được làm trống !")
    else:
        print("Đã hoàn tác thanh toán đơn hàng !")

def display_menu() -> None:
    print()
    print(
        f"======= HIGHLANDS MINI POS ======= \n"
        f"[1]. Xem thực đơn\n"
        f"[2]. Thêm món vào giỏ hàng\n"
        f"[3]. Xem giỏ hàng & tính tổng tiền\n"
        f"[4]. Thanh toán & xóa giỏ hàng\n"
        f"[5]. Thoát ca làm việc\n"
        f"=================================="
    )
    print()
    
    
def main():
    while True:
        display_menu()
        try:
            choose = int(input("Chọn chức năng: "))
        except ValueError: 
            print("Lựa chọn không phù hợp dữ liệu !")
            continue 
        
        match choose:
            case 1:
                print()
                display_drink_list(DRINK_MENU)
                print()
            case 2:
                print()
                add_a_drink(DRINK_MENU,current_order)
                print()
            case 3:
                print()
                show_cart(current_order)
                print()
            case 4:
                print()
                pay_product(current_order)
                print()
            case 5:
                print()
                print("Cảm ơn vì sử dụng chương trình")
                logging.info("Cashier logged out. System shutdown")
                print()
                break 
            case _:
                print()
                print("Lựa chọn phải từ [1 - 5] !")
                print()

if __name__ == "__main__":
    main()