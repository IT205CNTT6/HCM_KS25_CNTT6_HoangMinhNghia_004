# Kiểm tra giá trị đầu vào có rồng hay không
def check_space(prompt):
    while True:
        value = input(prompt)
        if len(value.strip()) == 0:
            print("Dữ liệu đầu vào không được để trống!")
        else:
            return value
        break
        

# Kiểm tra số lượng từ 1 đến 1,000
def check_quantity(prompt):
    while True:
        try:
            value = int(check_space(prompt))

            if value < 1 or value > 1000:
                print("Số lượng phải là số nguyên từ 1 đến 1,000")
            else:
                return value

        except ValueError:
            print("Số lượng phải là số nguyên!")



class Order:
    def __init__(self, id, customer_name, product_name, unit_price, quantity, shipping_fee, voucher):
        self.id = id
        self.customer_name = customer_name
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity
        self.shipping_fee = shipping_fee
        self.voucher = voucher
        self.total_amount = 0
        self.order_type = ""

    def calculate_total_amount(self):
        self.total_amount = self.unit_price * self.quantity + self.shipping_fee - self.voucher

    def classify_order(self):
        if self.total_amount > 10000000:
            self.order_type = "VIP"
        elif self.total_amount < 10000000:
            self.order_type = "Lớn"
        elif self.total_amount < 2000000:
            self.order_type = "Trung bình"
        else :
            self.order_type = "Nhỏ"


class OrderManager:
    def __init__(self):
        self.orders = []


    def show_all(self):
        if len(self.orders) == 0 :
            print("Danh sách đơn hàng đang rỗng!")
        else:
            print(f"{'Mã đơn hàng'} | {'Tên khách hàng'} | {'Tên sản phẩm'} | {'Đơn giá'} | {'Số lượng'} | {'Phí vận chuyển'} | {'Voucher'} | {'Tổng tiền'} | {'Phân loại đơn hàng'} ")
            for order in self.orders:
                print(f"{order.id} | {order.customer_name} | {order.product_name} | {order.unit_price} | {order.quantity} | {order.shipping_fee} | {order.voucher} | {order.total_amount} | {order.order_type} ")



    def add_order(self):
        while True:
            new_id = check_space("Nhập mã đơn hàng: ").upper()
        
            duplicated = False

            for o in self.orders:
                if o.order_id == new_id:
                    duplicated = True
                    break

            if duplicated:
                print("Mã đơn hàng đã tồn tại")
            else:
                break


     
        customer_name = check_space("Nhập tên khách hàng: ")
        product_name = check_space("Nhập tên sản phẩm: ")
        while True:
            unit_price = check_space("Nhập đơn giá: ")
            if len(unit_price) == 0:
                print("Dữ liệu không được để trống!")
            elif int(unit_price) < 0:
                print("Dữ liệu phải lớn hơn 0!")
            else:
                break

        while True:
            quantity = check_quantity("Nhập số lượng: ")
            if len(quantity) == 0:
                print("Dữ liệu không được để trống!")
            elif int(quantity) < 0:
                print("Dữ liệu phải lớn hơn 0!")
            else:
                break

        while True:
            shipping_fee = check_space("Nhập phí vận chuyển: ")
            if len(shipping_fee) == 0:
                print("Dữ liệu không được để trống!")
            elif int(shipping_fee) < 0:
                print("Dữ liệu phải lớn hơn 0!")
            else:
                break
        
        while True:
            voucher = check_space("Nhập voucher: ")
            if len(voucher) == 0:
                print("Dữ liệu không được để trống!")
            elif int(voucher) < 0:
                print("Dữ liệu phải lớn hơn 0!")
            else:
                break
        
         

        order = OrderManager(new_id, customer_name, product_name,unit_price, quantity, shipping_fee,voucher )

        order.calculate_total_amount()
        order.classify_order()

        self.orders.append(order)

        print("Thêm vận đơn thành công!")



    def update_order(self):
            if len(self.orders) == 0:
                print("Hệ thống chưa có mã đơn nào")
                return

            update_id = check_space("Nhập mã cần sửa: ").upper()
            
            
            found = False

            for o in self.orders:
                if o.order_id == update_id:

                    found = True

                    o.unit_price = check_space ("Đơn giá mới:")
                    o.quantity = check_quantity("Số lượng mới: ")
                    o.shipping_fee = check_space( "Phí vẩn chuyển mới: ")
                    o.voucher = check_space ("Voucher mới: ")
                    o.calculate_total_amount()
                    o.classify_order()
                    print("Cập nhật thành công!")
                    break

            if not found:
                print("Không tìm thấy mã đơn hàng!")
    

    def delete_order(self):

        if len(self.orders) == 0:
            print("Hệ thống chưa có đơn hàng nào")
            return
    
        delete_id = check_space("Nhập mã cần xóa: ").upper()
        found = False

        for o in self.orders:
            if o.order_id == delete_id:
                found = True
                choice = input( "Bạn có chắc muốn xóa  đơn hàng này khỏi hệ thống không? (Y/N): ")
                if choice.upper() == "Y":
                    self.orders.remove(o)
                    print("Xóa thành công!")
                else:
                    print("Hủy thao tác!")
                break

        if not found:
            print("Không tìm thấy vận đơn!")




def main():
    order_main = OrderManager()
    while True:
        print("""       
==================MENU===============
1. Hiển thị danh sách đơn hàng
2.Thêm đơn hàng mới
3. Cập nhật đơn hàng
4. Xóa đơn hàng
5. Tìm kiếm đơn hàng
6. Thoát
=======================================
 """)
        choice = input("Nhập vào lựa chọn: ")
        match choice:
            case "1":
                order_main.show_all()
            case "2":
                order_main.add_order()
            case "3":
                order_main.update_order()
            case "4":
                order_main.delete_order()
            case "5":
                pass
            case "6":
                print("Cảm ơn bạn đã sử dụng phần mềm!")
                print("Đã thoát chương  trình")
                break
            case _:
                print("Dữ liệu không hợp lệ!")

        

if __name__ == '__main__':
    main()
    