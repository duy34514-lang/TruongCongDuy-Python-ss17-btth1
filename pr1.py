raw_logs = []
processed_logs = []


def check_string(string):
    while True:
        string_out = input(f'vui lòng nhập {string}: ').strip()
        if not string_out:
            print(f'{string} không hợp lệ, vui lòng nhập lại')
            continue
        return string_out


def check_int(string, left=None, right=None):
    while True:
        try:
            if left is not None and right is not None:
                int_out = int(
                    input(f'nhập {string} trong khoảng {left}-{right}: '))
                if int_out < left or int_out > right:
                    print(
                        f'nhập {string} trong khoảng {left}-{right}, nhập lại')
                    continue
                return int_out
        except ValueError:
            print('vui lòng nhập số')


def clean_logs():
    global raw_logs

    print('--- NẠP DỮ LIỆU LOG ---')

    log_string = check_string(
        'chuỗi log thô (cách nhau bởi dấu chấm phẩy)')

    table = str.maketrans('', '', '!@#$')

    cleaned = log_string.translate(table)

    raw_logs = [log.strip() for log in cleaned.split(';') if log.strip()]

    print(f'Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.')


def filter_logs():
    global processed_logs

    if not raw_logs:
        print('Chưa có dữ liệu log, vui lòng thực hiện chức năng 1')
        return

    processed_logs = [
        log for log in raw_logs
        if 'ERROR' in log.upper() or 'CRITICAL' in log.upper()
    ]

    print('--- LỌC CẢNH BÁO ---')

    if not processed_logs:
        print('Không tìm thấy cảnh báo nguy hiểm.')
        return

    print(f'Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:')

    for log in processed_logs:
        print(f'- {log}')


def mask_ip_in_log(log):
    words = log.split()

    for index, word in enumerate(words):
        if '.' in word:
            ip_parts = word.split('.')

            if len(ip_parts) == 4:
                ip_parts[2] = '*'
                ip_parts[3] = '*'
                words[index] = '.'.join(ip_parts)

    return ' '.join(words)


def mask_ips():
    if not raw_logs:
        print('Chưa có dữ liệu log, vui lòng thực hiện chức năng 1')
        return

    if not processed_logs:
        print('Chưa có dữ liệu log nguy hiểm để mã hóa.')
        return

    print('--- MÃ HÓA IP ---')

    masked_logs = [mask_ip_in_log(log) for log in processed_logs]

    print('Báo cáo log an toàn:')

    for index, log in enumerate(masked_logs, start=1):
        print(f'{index}. {log}')

    return masked_logs


def display_menu():
    print('\n============= SECURITY LOG ANALYZER =============')
    print('1. Nhập và làm sạch dữ liệu Log thô')
    print('2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)')
    print('3. Mã hóa địa chỉ IP (Masking)')
    print('4. Đóng hệ thống')
    print('=================================================')


def main():
    while True:
        display_menu()

        choice = check_int('chức năng', 1, 4)

        if choice == 1:
            clean_logs()

        elif choice == 2:
            filter_logs()

        elif choice == 3:
            mask_ips()

        else:
            print('Đóng hệ thống thành công.')
            break


main()
