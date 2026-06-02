
# PHÂN TÍCH INPUT / OUTPUT:
#
# Input:
# - Lựa chọn menu chính: string
# - Lựa chọn menu phụ: string
# - Tên bài hát: string
# - Vị trí muốn chèn hoặc xóa: string nhập từ bàn phím, sau đó kiểm tra rồi ép int
#
# Output:
# - Hiển thị danh sách bài hát hiện tại
# - Thông báo thêm bài hát thành công
# - Thông báo xóa bài hát thành công
# - Hiển thị danh sách sau khi sắp xếp
# - Hiển thị 3 bài hát đầu tiên
# - Thông báo lỗi nếu nhập sai hoặc thao tác với danh sách rỗng
#
# ĐỀ XUẤT GIẢI PHÁP:
#
# - Dùng list để lưu danh sách bài hát.
# - Dùng append() để thêm bài hát vào cuối danh sách.
# - Dùng insert() để chèn bài hát vào vị trí bất kỳ.
# - Dùng remove() để xóa bài hát theo tên.
# - Dùng pop() để xóa bài hát theo vị trí.
# - Dùng sort() để sắp xếp danh sách theo bảng chữ cái.
# - Dùng len() để kiểm tra số lượng bài hát.
# - Dùng slicing [:3] để lấy 3 bài hát đầu tiên.
#
# THIẾT KẾ THUẬT TOÁN:
#
# Bước 1: Tạo playlist rỗng.
# Bước 2: Hiển thị menu chính bằng vòng lặp while True.
# Bước 3: Người dùng nhập lựa chọn.
# Bước 4:
#   - Nếu chọn 1: mở menu phụ thêm bài hát.
#   - Nếu chọn 2: xem danh sách phát.
#   - Nếu chọn 3: mở menu phụ xóa bài hát.
#   - Nếu chọn 4: mở menu phụ sắp xếp hoặc trích xuất.
#   - Nếu chọn 5: thoát chương trình.
#   - Nếu nhập sai: báo lỗi và quay lại menu chính.
#
# Lưu ý:
# - Không dùng int(input()) trực tiếp vì nếu người dùng nhập chữ như abc
#   thì chương trình sẽ crash.
# - Vì vậy ta nhập dạng string trước, dùng isdigit() để kiểm tra,
#   sau đó mới chuyển sang int.


playlist = []


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DANH SÁCH PHÁT NHẠC =====")
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát chương trình")
    print("================================================")

    main_choice = input("Nhập lựa chọn của bạn (1-5): ").strip()

    if main_choice == "1":
        print("\n===== THÊM BÀI HÁT VÀO DANH SÁCH PHÁT =====")
        print("1. Thêm bài hát vào cuối danh sách")
        print("2. Chèn bài hát vào vị trí mong muốn")

        sub_choice = input("Nhập lựa chọn của bạn: ").strip()

        if sub_choice == "1":
            song_name = input("Nhập tên bài hát: ").strip()

            # Kiểm tra tên bài hát rỗng để tránh thêm dữ liệu vô nghĩa.
            if song_name == "":
                print("Tên bài hát không được để trống.")
            else:
                playlist.append(song_name)
                print(f"Đã thêm bài hát '{song_name}' vào cuối danh sách.")
                print(f"Số lượng bài hát hiện tại: {len(playlist)}")

        elif sub_choice == "2":
            song_name = input("Nhập tên bài hát: ").strip()

            if song_name == "":
                print("Tên bài hát không được để trống.")
            else:
                position_input = input("Nhập vị trí muốn chèn: ").strip()

                # isdigit() chỉ cho phép số nguyên không âm.
                # Nếu nhập abc, @, 2.5 hoặc -1 thì đều không hợp lệ.
                if position_input.isdigit() == False:
                    print("Vị trí không hợp lệ.")
                else:
                    position = int(position_input)

                    # Người dùng thường nhập vị trí bắt đầu từ 1.
                    # Nhưng index trong Python bắt đầu từ 0.
                    # Vì vậy muốn chèn vào vị trí 1 thì index thật là 0.
                    insert_index = position - 1

                    # Vị trí hợp lệ khi nằm trong khoảng từ 1 đến len(playlist) + 1.
                    # Ví dụ list có 3 bài thì được chèn vị trí 1, 2, 3 hoặc 4.
                    if position < 1 or position > len(playlist) + 1:
                        print("Vị trí không hợp lệ.")
                    else:
                        playlist.insert(insert_index, song_name)
                        print(f"Đã chèn bài hát '{song_name}' vào vị trí {position}.")
                        print(f"Số lượng bài hát hiện tại: {len(playlist)}")

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

    elif main_choice == "2":
        print("\n===== DANH SÁCH PHÁT HIỆN TẠI =====")

        if len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")
        else:
            for index in range(len(playlist)):
                print(f"{index + 1}. {playlist[index]}")

    elif main_choice == "3":
        if len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")
        else:
            print("\n===== XÓA BÀI HÁT KHỎI DANH SÁCH =====")
            print("1. Xóa bài hát theo tên")
            print("2. Xóa bài hát theo số thứ tự")

            sub_choice = input("Nhập lựa chọn của bạn: ").strip()

            if sub_choice == "1":
                song_name = input("Nhập tên bài hát cần xóa: ").strip()

                # Xóa theo tên có phân biệt hoa thường.
                # Ví dụ "abc" khác "ABC".
                if song_name in playlist:
                    playlist.remove(song_name)
                    print(f"Đã xóa bài hát {song_name} khỏi danh sách")
                else:
                    print("Không tìm thấy bài hát trong danh sách phát.")

            elif sub_choice == "2":
                position_input = input("Nhập số thứ tự bài hát cần xóa: ").strip()

                if position_input.isdigit() == False:
                    print("Vị trí không hợp lệ.")
                else:
                    position = int(position_input)
                    delete_index = position - 1

                    # Vị trí xóa hợp lệ phải từ 1 đến len(playlist).
                    if position < 1 or position > len(playlist):
                        print("Vị trí không hợp lệ.")
                    else:
                        deleted_song = playlist.pop(delete_index)
                        print(f"Đã xóa bài hát {deleted_song} khỏi danh sách")

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

    elif main_choice == "4":
        if len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")
        else:
            print("\n===== SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH =====")
            print("1. Sắp xếp danh sách theo bảng chữ cái")
            print("2. Nghe thử 3 bài hát đầu tiên")

            sub_choice = input("Nhập lựa chọn của bạn: ").strip()

            if sub_choice == "1":
                # sort() sẽ làm thay đổi trực tiếp danh sách gốc.
                playlist.sort()

                print("Danh sách sau khi sắp xếp:")
                for index in range(len(playlist)):
                    print(f"{index + 1}. {playlist[index]}")

            elif sub_choice == "2":
                # Slicing [:3] lấy tối đa 3 bài đầu tiên.
                # Nếu playlist chỉ có 1 hoặc 2 bài thì Python vẫn xử lý bình thường.
                preview_songs = playlist[:3]

                print("3 bài hát đầu tiên trong danh sách:")
                for index in range(len(preview_songs)):
                    print(f"{index + 1}. {preview_songs[index]}")

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

    elif main_choice == "5":
        print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
