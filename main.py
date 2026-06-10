orders = [
    {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
    {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
]

max_id_length = len('MÃ ĐƠN')
max_name_length = len('TÊN ĐẠI LÝ')
max_price_length = len('GIÁ TRỊ (VND)')
max_status_length = len('TRẠNG THÁI')

ERRORS = {
    "ERR_01": "[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống!",
    "ERR_02": "[Lỗi]: Giá trị đơn hàng phải là số tiền lớn hơn 0!",
    "ERR_03": "[Lỗi]: Không tìm thấy đơn hàng nào!",
    "ERR_04": "[Lỗi]: Đơn hàng này đã được thanh toán trước đó!",
    "ERR_05": "[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!",
    "ERR_EMPTY": "[Lỗi]: Không được để trống dữ liệu!",
    "ERR_EMPTY_LIST": "[Lỗi]: Danh sách đơn hàng hiện đang trống!"
}


def format_display(id, name, price, status):
    price_format = f"{price:<{max_price_length}}" if isinstance(price, str) else f"{price:<{max_price_length},}"
    formated = f"{id:<{max_id_length}} | {name:<{max_name_length}} | {price_format} | {status:<{max_status_length}}"

    return formated

def show_orders(orders_list):
    if(len(orders_list) == 0):
        print(ERRORS['ERR_EMPTY_LIST'])
    
    global max_id_length
    global max_name_length
    global max_price_length
    global max_status_length

    for i in range(len(orders_list)):
        if(len(orders_list[i]['id']) > max_id_length):
            max_id_length = len(orders_list[i]['id'])
        if(len(orders_list[i]['name']) > max_name_length):
            max_name_length = len(orders_list[i]['name'])
        if(len(f"{orders_list[i]['price']}") > max_price_length):
            max_price_length = len(f"{orders_list[i]['price']}")
        if(len(orders_list[i]['status']) > max_status_length):
            max_status_length = len(orders_list[i]['status'])
    header = format_display("MÃ ĐƠN", "TÊN ĐẠI LÝ", "GIÁ TRỊ (VND)", "TRẠNG THÁI") 

    print("--- DANH SÁCH ĐƠN HÀNG ĐẠI LÝ ---")
    print(header)
    print("-"*len(header))
    for i in range(len(orders_list)):
        print(format_display(orders_list[i]['id'], orders_list[i]['name'], orders_list[i]['price'], orders_list[i]['status']))


def create_order(orders_list):
    print("— TẠO MỚI ĐƠN HÀNG —")

    while True:
        order_id = input("Nhập mã đơn hàng: ").strip().upper()
        if not order_id:
            print("[Lỗi]: Mã đơn hàng không được để trống!")
            continue
        break

    for order in orders_list:
        if order['id'] == order_id:
            print(ERRORS['ERR_01'] + " (ERR-01)")
            return

    while True:
        agent_name = input("Nhập tên đại lý: ").strip()
        if not agent_name:
            print("[Lỗi]: Tên đại lý không được để trống!")
            continue
        if agent_name.isdigit():
            print("[Lỗi]: Tên đại lý không hợp lệ!")
            continue
        break

    while True:
        raw_price = input("Nhập giá trị đơn hàng (VND): ").strip()
        if int(raw_price) <= 0:
            print(ERRORS['ERR-02'])
            continue
        total_amount = int(raw_price)
        break

    new_order = {
        'id': order_id,
        'name': agent_name,
        'price': total_amount,
        'status': 'Unpaid'
    }
    orders_list.append(new_order)
    print(f"[Thành công]: Đơn hàng {order_id} đã được tạo thành công!")

def update_orders_status(orders):
    print("--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")

    while True:
        order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip()
        if len(order_id) == 0:
            print("Mã đơn hàng không được để trống!")
            continue
        else:
            break

    order_found = None
    isFound = False
    for order in orders:
        if order["id"].lower() == order_id.lower():
            order_found = order
            isFound = True
            break
    else:
        print(f'{ERRORS["ERR_03"]} {order_id}!')
    
    if isFound:
        if order_found["status"] == "Unpaid":
            order_found["status"] = "Paid"
            print(f"Tìm thấy đơn hàng của: {order_found["name"]} (Giá trị: {order_found["price"]})")
            print(f"[Thành công]: Đơn hàng {order_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN!")
        elif order_found["status"] == "Paid":
            print(f'{ERRORS["ERR_04"]}')


# HÀM TÍNH TOÁN DOANH THU & CHIẾT KHẤU
def calculate_financials(orders):
    """
    Hàm tính tổng doanh thu và chiết khấu doanh nghiệp.

    Chức năng:
    - Lọc các đơn hàng có trạng thái "Paid"
    - Tính tổng doanh thu thực tế
    - Áp dụng quy tắc chiết khấu:
        + Nếu doanh thu >= 100,000,000 VND -> chiết khấu 5%
        + Ngược lại -> chiết khấu 0%

    Parameters:
        orders (list): Danh sách đơn hàng dạng List[Dictionary]

    Returns:
        tuple:
            total_revenue (int | float):
                Tổng doanh thu của các đơn đã thanh toán

            discount_percent (int):
                Phần trăm chiết khấu áp dụng

            discount_amount (float):
                Số tiền chiết khấu doanh nghiệp nhận được
    """

    total_revenue = 0

    # LỌC CÁC ĐƠN HÀNG ĐÃ THANH TOÁN
    for order in orders:

        if order["status"] == "Paid":
            total_revenue += order["price"]

    # MẶC ĐỊNH
    discount_percent = 0
    discount_amount = 0

    # KIỂM TRA MỐC CHIẾT KHẤU
    if total_revenue >= 100000000:

        discount_percent = 5
        discount_amount = total_revenue * 0.05

    # TRẢ VỀ DỮ LIỆU DẠNG TUPLE
    return total_revenue, discount_percent, discount_amount


# HỆ THỐNG MENU
while True:

    print("\n========== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG ==========")
    print("1. Xem danh sách đơn hàng")
    print("2. Tạo mới đơn hàng")
    print("3. Cập nhật trạng thái thanh toán")
    print("4. Tính tổng doanh thu & Chiết khấu")
    print("5. Thoát")
    print("================================================")

    choice = input("Mời chọn chức năng (1-5): ").strip()

    match choice:

        # 1. XEM DANH SÁCH ĐƠN HÀNG
        case "1":
            show_orders(orders)

        # 2. TẠO MỚI ĐƠN HÀNG
        case "2":
            create_order(orders)

        # 3. CẬP NHẬT TRẠNG THÁI THANH TOÁN
        case "3":
            update_orders_status(orders)

        # 4. TÍNH DOANH THU & CHIẾT KHẤU
        case "4":

            # KIỂM TRA DANH SÁCH RỖNG
            if len(orders) == 0:
                print(ERRORS["ERR_EMPTY_LIST"])
                continue

            # GỌI HÀM TÍNH TOÁN
            total_revenue, discount_percent, discount_amount = calculate_financials(orders)

            # HIỂN THỊ BÁO CÁO
            print("\n—— BÁO CÁO TÀI CHÍNH DOANH NGHIỆP ——")

            print(
                f"+ Tổng doanh thu thực tế (Đã thanh toán): "
                f"{total_revenue:,.0f} VND"
            )

            print(
                f"+ Tỷ lệ chiết khấu áp dụng: "
                f"{discount_percent}%"
            )

            print(
                f"+ Số tiền chiết khấu đại lý nhận lại: "
                f"{discount_amount:,.0f} VND"
            )

        # 5. THOÁT
        case "5":
            print("Đã thoát chương trình.")
            break
        
        # Lựa chọn không hợp lệ
        case _:
            print(ERRORS["ERR_05"])
