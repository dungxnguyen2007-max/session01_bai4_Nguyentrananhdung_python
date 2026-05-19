Patient_id = input("Hãy nhập mã bệnh nhân: ")
Temperature = input("Hãy nhập nhiệt độ cơ thể: ")
Heartbeat = input("Hãy nhập nhịp tim: ")

Temperature_type = float(Temperature)
Heartbeat_type = int(Heartbeat)

print(f"""
        --- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---
        Mã bệnh nhân: {Patient_id}
        Nhiệt độ cơ thể: {Temperature_type}
        => Kiểu dữ liệu hệ thống ghi nhận: {type(Temperature_type)}
        Nhịp tim: {Heartbeat_type} nhịp/phút
        => Kiểu dữ liệu hệ thống ghi nhận: {type(Heartbeat_type)}
        -----------------------------------------------------------
        Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!
    """)