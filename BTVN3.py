"""
Đặt tên biến và hàm theo chuẩn PEP 8
Trong Python, tên biến và tên hàm nên sử dụng snake_case để đọc hiển tốt hơn và dễ nhìn.
Đặt tên rõ nghĩa giúp người đọc dễ hiểu mục đích của biến và hàm mà không cần xem chi tiết bên trong.

Vai trò của Logging
Logging giúp ghi lại các hoạt động của hệ thống trong quá trình chạy.
Khi xảy ra lỗi hoặc sự cố, lập trình viên có thể mở file log để kiểm tra nguyên nhân thay vì phải chạy lại chương trình.

Trong bài này sử dụng file:
tournament_app.log
Định dạng log: [Thời gian] - [Cấp độ Log] - [Tin nhắn]

Lợi ích của việc chia hàm
Mỗi chức năng được tách thành một hàm riêng giúp:
Dễ đọc và dễ bảo trì.
Dễ kiểm tra lỗi.
Dễ tái sử dụng.
Thuận tiện cho việc viết Unit Test.

Vai trò của Exception Handling
Chương trình không bị sập đột ngột.
Hiển thị thông báo lỗi dễ hiểu.
Ghi log để phục vụ việc kiểm tra sau này.
"""

import logging

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed",
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending",
    },
]


def display_matches(match_list):
    """Hiển thị danh sách trận đấu."""
    logging.info("Người dùng xem danh sách trận đấu.")

    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | {'Trạng thái'}")
    print("-" * 70)

    for match in match_list:
        try:
            score = f"{match['score_a']}-{match['score_b']}"

            print(
                f"{match['match_id']:<10} | "
                f"{match['team_a']:<15} | "
                f"{match['team_b']:<15} | "
                f"{score:<7} | "
                f"{match['status']}"
            )

        except KeyError as error:
            logging.error(f"Thiếu khóa: {error}")


def add_match(match_list):
    """Thêm trận đấu mới."""
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip().upper()

    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning("Người dùng cố gắng thêm trận đấu với mã trận trống.")
        return

    for match in match_list:
        if match["match_id"] == match_id:
            print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(f"Mã trận đấu {match_id} đã tồn tại.")
            return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logging.warning("Người dùng cố gắng thêm trận đấu với tên đội trống.")
        return

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending",
    }

    match_list.append(new_match)

    print(f"Thành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Trận đấu {match_id} được thêm thành công")


def get_score(team_name):
    """Nhập điểm hợp lệ cho đội."""
    while True:
        try:
            score = int(input(f"Nhập điểm {team_name}: ").strip())

            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Phát hiện nhập điểm âm: {score}")
                continue

            return score

        except ValueError as error:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Nhập điểm không hợp lệ. Lỗi: {error}")


def update_score(match_list):
    """Cập nhật tỷ số trận đấu."""
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")

    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip().upper()

    target_match = None

    for match in match_list:
        if match["match_id"] == match_id:
            target_match = match
            break

    if target_match is None:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")

        logging.warning(f"Người dùng cố gắng cập nhật trận đấu không tồn tại {match_id}")
        return

    print(
        f"\nTrận đấu: "
        f"{target_match['team_a']} vs "
        f"{target_match['team_b']} "
        f"({target_match['status']})"
    )

    score_a = get_score("Đội A")
    score_b = get_score("Đội B")

    target_match["score_a"] = score_a
    target_match["score_b"] = score_b

    if score_a == 0 and score_b == 0:
        confirm = (input("Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower())

        if confirm == "y":
            target_match["status"] = "Completed"
        else:
            target_match["status"] = "Pending"

    else:
        target_match["status"] = "Completed"

    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")

    logging.info(f"Tỷ số trận đấu {match_id} được cập nhật thành công")


def determine_winner(match):
    """Xác định đội chiến thắng."""
    if match["status"] == "Pending":
        return "Not Started"

    if match["score_a"] > match["score_b"]:
        return match["team_a"]

    if match["score_b"] > match["score_a"]:
        return match["team_b"]

    return "Draw"


def generate_report(match_list):
    """Tạo báo cáo giải đấu."""
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")

    completed_count = 0

    for match in match_list:
        try:
            if match["status"] == "Completed":
                winner = determine_winner(match)

                print(
                    f"{match['match_id']}: "
                    f"{match['team_a']} "
                    f"{match['score_a']}-"
                    f"{match['score_b']} "
                    f"{match['team_b']} "
                    f"| Kết quả: {winner}"
                )

                completed_count += 1

        except KeyError as error:
            logging.error(f"Thiếu khóa trong dữ liệu trận đấu: {error}")

    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")

    print(f"\nTổng số trận đã hoàn thành: " f"{completed_count}")

    logging.info("Người dùng tạo báo cáo giải đấu.")


def main():
    """Hàm điều khiển chương trình."""
    while True:
        print("""
===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====
1. Hiển thị lịch thi đấu & Kết quả
2. Thêm trận đấu mới
3. Cập nhật tỷ số trận đấu
4. Báo cáo thống kê
5. Thoát chương trình
==================================================
""")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_matches(matches)

        elif choice == "2":
            add_match(matches)

        elif choice == "3":
            update_score(matches)

        elif choice == "4":
            generate_report(matches)

        elif choice == "5":
            logging.info("Hệ thống quản lý giải đấu đã đóng.")

            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ.")

            logging.warning("Lựa chọn menu không hợp lệ đã được chọn")


if __name__ == "__main__":
    main()
