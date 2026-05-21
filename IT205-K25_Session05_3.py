room_count = int(input("Nhập số lượng phòng học: "))


if room_count <= 0:
    print("Số lượng phòng học không hợp lệ\nChương trình kết thúc")
else:
    for i in range(1, room_count + 1):
        rows = int(input(f"\nNhập số hàng phòng {i}: "))
        cols = int(input(f"Nhập số ghế phòng {i}: "))
        
        if rows > 10 or cols > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
            
        if rows <= 0 or cols <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
            
        print(f"Sơ đồ phòng {i}:")
        for r in range(rows):
            for c in range(cols):
                print("*", end="")
            print()      