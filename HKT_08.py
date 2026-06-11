

car_list = []

choice = 0
while choice != 8:
    print("""======================MENU=======================
                1.Hiển thị danh sách đội xe
                2.Bổ sung xe mới vào đội
                3.Cập nhật nhật ký hành trình
                4.Xóa xe khỏi đội
                5.Tìm kiếm phương tiện
                6.Thống kê hiệu suất hạm đội
                7.Phân loại hiệu suát tự động
                8.Thoát
          """)
    
    while True:
        choice = input("nhập lựa chọn : ")
        if(choice.isdecimal()):
            choice = int(choice)
            if(choice < 1 or choice > 8):
                print("sai, nhập từ 1-->8")
                continue
            break
        else:
            print("phải nhập số (nhập từ 1-->8)")
            
    match choice:
        case 1:
            print("1.Hiển thị danh sách đội xe")
            if(len(car_list)):
                print("========danh sách xe==============")
                print(f"{"STT":<10} | {"ID":<10} | {"Biển số":<30} | {"Định mức":<10} | {"km":<10} | {"tiêu thụ thực":<20} | {"chỉ số hao":<10} | {"trạng thái":<20}")
                for i,car in enumerate (car_list,1):
                    # if(car["index_used"] < 0):
                    #     car["status"] = "tiet kiệm"
                    # elif(0 <= car["index_used"] < 2):
                    #     car["status"] = "tieu chuan"
                    # elif(2 <= car["index_used"] < 8):
                    #     car["status"] = "co dau hieu tieu hao"
                    # else:
                    #     car["status"] = "qua tai, that thoat"
                        
                    print(f"{i:<10} | {car["id"]:<10} | {car["number"]:<30} | {car["used_base"]:<10} | {car["km"]:<10} | {car["real_used"]:<20} | {car["index_used"]:<10} | {car["status"]:<20} \n")
                    
            else:
                print("chưa có xe nao ")

                    
                    
        case 2:
            print("2.Bổ sung xe mới vào đội")
            
        