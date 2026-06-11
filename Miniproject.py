import logging
import sys
logging.basicConfig(
    level=logging.WARNING, 
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[logging.StreamHandler(sys.stdout)]
)

def show_devices(devices):
    print("—— DANH SÁCH THIẾT BỊ GIÁM SÁT ——")
    if not devices:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return
    print(f"{'MÃ TB':<5} | {'VỊ TRÍ PHÂN XƯỞNG':<25} | {'CHỈ SỐ CŨ':>9} | {'CHỈ SỐ MỚI':>10} | {'TRẠNG THÁI':<10}")
    print("-" * 75)
    for d in devices:
        print(f"{d['id']:<5} | {d['location']:<25} | {d['old_index']:>9} | {d['new_index']:>10} | {d['status']:<10}")
def update_indices(devices):
    print("—— CẬP NHẬT CHỈ SỐ ĐIỆN ——")
    dev_id = input("Nhập mã thiết bị: ").strip()
    
    target_dev = None
    for d in devices:
        if d['id'] == dev_id:
            target_dev = d
            break
    if not target_dev:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống")
        return
    while True:
        try:
            old_idx = int(input("Nhập chỉ số cũ: "))
            if old_idx < 0:
                print("Chỉ số phải lớn hơn hoặc bằng 0. Vui lòng nhập lại.")
                continue               
            new_idx = int(input("Nhập chỉ số mới: "))
            if new_idx < 0:
                print("Chỉ số phải lớn hơn hoặc bằng 0. Vui lòng nhập lại.")
                continue               
            if new_idx < old_idx:
                print("[Lỗi] (ERR-E02): Chỉ số mới không được nhỏ hơn chỉ số cũ. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("[Lỗi] Định dạng nhập vào không phải là số hợp lệ. Vui lòng nhập lại!")

    target_dev['old_index'] = old_idx
    target_dev['new_index'] = new_idx
    print(f"[Thành công]: Thiết bị {dev_id} đã được cập nhật số liệu mới")
def activate_warning(devices):
    print("—— KÍCH HOẠT TRẠNG THÁI CẢNH BÁO ——")
    dev_id = input("Nhập mã thiết bị cần duyệt: ").strip()  
    target_dev = None
    for d in devices:
        if d['id'] == dev_id:
            target_dev = d
            break
            
    if not target_dev:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống")
        return
        
    if target_dev['status'].upper() == 'OVERLOAD':
        print("[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
        return

    consumption = target_dev['new_index'] - target_dev['old_index']
    print(f"Tìm thấy thiết bị tại: {target_dev['location']} (Lượng tiêu thụ: {consumption:,} kWh)")

    if consumption > 5000:
        target_dev['status'] = 'Overload'
        logging.warning(f"[Cảnh báo]: Thiết bị {dev_id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!")
        print(f"[Thành công]: Thiết bị {dev_id} đã được kích hoạt trạng thái OVERLOAD!")

def calculate_energy_financials(devices):
    total_consumption = sum((d['new_index'] - d['old_index']) for d in devices)
    discount_percentage = 3 if total_consumption >= 50000 else 0
    total_cost_after = total_consumption * 3000 * (1 - discount_percentage / 100)
    return (total_consumption, discount_percentage, int(total_cost_after))

def main():
    devices = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
        {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
    ]

    while True:
        print("\n========================================================")
        print("   SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN")
        print("========================================================")
        print("1. Xem danh sách thiết bị giám sát")
        print("2. Cập nhật chỉ số điện tiêu thụ (Check-in)")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát chương trình")
        print("========================================================")
        
        try:
            choice = int(input("Mời chọn chức năng (1-5): "))
        except ValueError:
            print("[Lỗi] Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == 1:
            show_devices(devices)
        elif choice == 2:
            update_indices(devices)
        elif choice == 3:
            activate_warning(devices)
        elif choice == 4:
            print("—— BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG ——")
            total_cons, discount, final_cost = calculate_energy_financials(devices)
            print(f"+ Tổng lượng điện tiêu thụ thực tế: {total_cons:,} kWh")
            print(f"+ Tỷ lệ chiết khấu áp dụng từ nhà nước: {discount}%")
            print(f"+ Tổng chi phí năng lượng phải trả sau chiết khấu: {final_cost:,} VND")
        elif choice == 5:
            print("Cảm ơn bạn đã sử dụng phần mềm Smart Energy Monitor!")
            print("[Chương trình kết thúc]")
            break
        else:
            print("Vui lòng chọn số từ 1 đến 5.")

if __name__ == "__main__":
    main()