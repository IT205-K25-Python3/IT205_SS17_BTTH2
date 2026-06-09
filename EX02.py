import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
    "P04-Sạc Dự Phòng-300000", 
    "P05-Chuột Gaming-250000VND-4.2" 
]

def parse_product(product_str):

    parts = product_str.split('-')
    
    if len(parts) != 4:
        raise ValueError("Thiếu dữ liệu")
    
    code, name, price_str, rating_str = parts
    
    try:
        price_clean = ''.join(filter(str.isdigit, price_str))
        if not price_clean:
            raise ValueError("Giá không hợp lệ")
        price = int(price_clean)
    except ValueError:
        raise ValueError("Không thể chuyển đổi giá")

    try:
        rating = float(rating_str)
    except ValueError:
        raise ValueError("Không thể chuyển đổi rating")

    return {
        "code": code,
        "name": name,
        "price": price,
        "rating": rating
    }

def display_labels(products):

    print("\n--- DANH SÁCH TEM NHÃN ---")
    
    template = "Mã: {code:<10} | Tên: {name:<20} | Giá: {price:,.0f} VND | Rating: {rating}*"
    
    for prod_str in products:
        try:
            data = parse_product(prod_str)
            print(template.format_map(data))
        except ValueError as e:
            code = prod_str.split('-') if '-' in prod_str else "Unknown"
            print(f"Bỏ qua sản phẩm [{code}] do sai cấu trúc dữ liệu: {e}")

def sort_products(products):

    print("\n--- SẮP XẾP SẢN PHẨM ---")
    
    valid_products = []
    for prod_str in products:
        try:
            valid_products.append(parse_product(prod_str))
        except ValueError:
            continue

    if not valid_products:
        print("Không có sản phẩm hợp lệ để sắp xếp.")
        return

    valid_products.sort(key=lambda x: (-x['rating'], x['price']))

    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for index, prod in enumerate(valid_products, 1):
        print(f"{index}. {prod['code']}-{prod['name']}-{prod['price']}-{prod['rating']}")
        if index > 1 and valid_products[index-1] ['rating'] == prod['rating']:
             print("   (Cùng rating nhưng giá rẻ hơn)")

def calculate_total_value(products):

    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    
    prices = []
    for prod_str in products:
        try:
            data = parse_product(prod_str)
            prices.append(data['price'])
        except ValueError:
            continue
    
    if not prices:
        print("Không có dữ liệu giá hợp lệ.")
        return

    total = functools.reduce(lambda x, y: x + y, prices)
    
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,.0f} VND.")

def close_system():

    print("Đang đóng hệ thống... Tạm biệt!")
    return False

def main():

    while True:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
        print("2. Sắp xếp sản phẩm thông minh (sort key)")
        print("3. Tính tổng giá trị kho hàng (reduce)")
        print("4. Đóng hệ thống")
        print("================================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == '1':
            display_labels(product_list)
        elif choice == '2':
            sort_products(product_list)
        elif choice == '3':
            calculate_total_value(product_list)
        elif choice == '4':
            if not close_system():
                break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại (1-4).")

if __name__ == "__main__":
    main()