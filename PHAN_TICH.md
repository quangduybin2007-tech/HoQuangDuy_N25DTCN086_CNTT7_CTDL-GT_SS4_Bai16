# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `choose_count_v1(n, k)` | `n`, `k`: `int`, số hộp và số hộp cần chọn | `int`: số cách chọn; ví dụ `(5, 2)` trả về `10` | Bẫy 1: `k = 0` hoặc `k = n` với `n >= 0` trả về `1`. Bẫy 2: `k < 0` hoặc `k > n` trả về `0`. Bẫy 3: `n < 0` trả về `0`; `(0, 0)` trả về `1`. Bẫy 4–5: trả về số nguyên chính xác cho `(40, 20)` và `(300, 150)`. |
| `choose_count_v2(n, k)` | `n`, `k`: `int` | `int`: số cách chọn; ví dụ `(5, 2)` trả về `10` | Giống `choose_count_v1` trong cả 5 bẫy, không dùng đệ quy. |
| `prize_message(n, k)` | `n`, `k`: `int` | `str`: `Có 10 cách chọn 2 ô trong 5 ô.` | Bẫy 1: chọn hết với `n > 0` in `Có 1 cách chọn ...`; chọn 0 ô báo dữ liệu không hợp lệ. Bẫy 2: `k > n` với `n, k > 0` báo `Không đủ ô: cần chọn 6 ô nhưng chỉ có 4 ô.` (ví dụ 4, 6); `k < 0` báo dữ liệu không hợp lệ. Bẫy 3: `n <= 0` hoặc `k <= 0` trả về `Dữ liệu trò chơi không hợp lệ.` Bẫy 4–5: trả thông báo có kết quả nguyên chính xác, trong giới hạn 2 giây trên máy đo. |

Hai hàm đếm tuân theo quy ước tổ hợp (chọn 0 hộp có 1 cách). Riêng thông báo trò chơi yêu cầu cả `n` và `k` dương; nếu dữ liệu không hợp lệ thì kiểm tra điều kiện này trước điều kiện thiếu ô.

## 2. Giải pháp 1

**Ý tưởng:** Đệ quy theo công thức Pascal: số cách chọn k hộp trong n hộp bằng tổng số cách chọn và không chọn hộp cuối. Dùng `lru_cache` để ghi nhớ kết quả từng cặp `(n, k)` trong một lần tính, tránh tính lại bài toán con đã gặp. Tận dụng tính đối xứng, thay k bằng `min(k, n-k)` trước khi gọi đệ quy.

**Minh họa trên ví dụ ở mục 1:**

- `C(5, 2) = C(4, 1) + C(4, 2) = 4 + 6 = 10`.
- `C(3, 1)` xuất hiện trong cả hai nhánh; sau khi tính lần đầu, lần sau lấy từ bộ nhớ đệm.

**Mã giả:**

```text
CHOOSE_COUNT_V1(n, k):
    nếu n < 0 hoặc k < 0 hoặc k > n: trả về 0
    tạo hàm COUNT có bộ nhớ đệm mới
    trả về COUNT(n, min(k, n - k))

COUNT(n, k):
    nếu đã có kết quả trong bộ nhớ đệm: trả về kết quả đó
    nếu k = 0 hoặc k = n: trả về 1
    kết quả = COUNT(n - 1, k - 1) + COUNT(n - 1, k)
    lưu kết quả vào bộ nhớ đệm
    trả về kết quả
```

**Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:**

1. Trường hợp cơ sở: `k = 0` hoặc `k = n`, trả về 1. Dữ liệu ngoài khoảng được xử lý trước khi đệ quy.
2. Phần ghép: cộng kết quả của hai bài toán con `C(n-1,k-1)` và `C(n-1,k)`.
3. Tiến về cơ sở: n giảm 1 sau mỗi lời gọi, k giữ nguyên hoặc giảm 1; cuối cùng k bằng 0 hoặc n.

Độ sâu lớn nhất của các lời gọi COUNT là không quá n với n >= 1 (O(n)); trường hợp chọn 0 hoặc chọn hết chỉ cần một lời gọi COUNT. Còn có khung hàm bên ngoài và chi phí của bộ nhớ đệm. Với n = 300, k = 150, môi trường thử nghiệm thực hiện thành công. Với n rất lớn vẫn có thể gặp giới hạn đệ quy.

## 3. Giải pháp 2

**Ý tưởng:** Quy hoạch động từ dưới lên, sử dụng mảng `dp` một chiều với `dp[j]` là số cách chọn j hộp trong số hộp đã xét. Mỗi hàng mới cập nhật từ phải sang trái theo công thức Pascal để không ghi đè dữ liệu của hàng trước trước khi dùng. Thay k bằng `min(k, n-k)` để giảm bộ nhớ và số phép tính.

**Minh họa trên ví dụ ở mục 1:**

```text
Ban đầu:       [1, 0,  0]
Sau hộp thứ 1: [1, 1,  0]
Sau hộp thứ 2: [1, 2,  1]
Sau hộp thứ 3: [1, 3,  3]
Sau hộp thứ 4: [1, 4,  6]
Sau hộp thứ 5: [1, 5, 10]
```

Kết quả `dp[2] = 10`.

**Mã giả:**

```text
CHOOSE_COUNT_V2(n, k):
    nếu n < 0 hoặc k < 0 hoặc k > n: trả về 0
    k = min(k, n - k)
    nếu k = 0: trả về 1
    tạo dp có k + 1 phần tử bằng 0
    dp[0] = 1
    với i từ 1 đến n:
        với j từ min(i, k) giảm đến 1:
            dp[j] = dp[j] + dp[j - 1]
    trả về dp[k]
```

**Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:** Không áp dụng vì giải pháp dùng vòng lặp. Độ sâu call stack O(1).

## 4. Đo thời gian và số lời gọi

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 |
|---|---:|---:|---:|---:|
| n = 16, k = 8 | 0.000012394 | 0.000004827 | 129 (80 miss, 49 hit) | 1 |
| n = 18, k = 9 | 0.000015862 | 0.000006323 | 163 (99 miss, 64 hit) | 1 |
| n = 20, k = 10 | 0.000020710 | 0.000007604 | 201 (120 miss, 81 hit) | 1 |
| n = 22, k = 11 | 0.000023044 | 0.000008728 | 243 (143 miss, 100 hit) | 1 |

**Phiên bản Python và máy đo:** Python 3.13.5, Linux x86_64, CPU AMD EPYC 9V74 (môi trường kiểm thử, không phải máy cá nhân của người học).

Dùng `timeit.repeat` với `number=200`, `repeat=5`, lấy thời gian nhỏ nhất của 5 nhóm đo rồi chia cho 200 để có số giây mỗi lần gọi. Mỗi lần gọi GP1 tạo bộ nhớ đệm mới nên không đo nhầm kết quả đã lưu từ lần gọi trước. Số lời gọi GP1 là tổng `hits + misses` của hàm COUNT (không tính hàm bọc bên ngoài); GP2 chỉ có một lần gọi hàm, không có lời gọi đệ quy. File `do_thoi_gian.py` tái lập phép đo.

Các kết quả phụ thuộc phần cứng, phiên bản Python và tải hệ thống; không nên kết luận chỉ từ một lần chạy. Số thực chỉ xuất hiện khi đo thời gian, không dùng để tính số cách chọn.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(nk) | O(nk) |
| Bộ nhớ phụ, kể cả call stack (Big-O) | O(nk) bộ nhớ đệm + O(n) call stack, tổng O(nk) khi k >= 1 | O(k) mảng dp, O(1) call stack |
| Kết quả đo | 0.000023044 giây với n = 22, k = 11 | 0.000008728 giây với n = 22, k = 11, nhanh hơn trên máy đo |
| Dễ đọc, dễ bảo trì | Công thức trực quan; cần quản lý cache và giới hạn đệ quy | Không cần cache đệ quy; cần chú ý cập nhật dp từ phải sang trái |
| Phù hợp với bối cảnh | Xử lý được 300 chọn 150 trong môi trường đo, nhưng tốn bộ nhớ và có giới hạn stack | Phù hợp bản đồ lớn, tiết kiệm bộ nhớ và không lo tràn stack |

Big-O trên dùng mô hình đếm phép toán số nguyên và số ô lưu trữ, với k được rút gọn thành min(k, n-k). Trường hợp k = 0 trả về ngay với thời gian và bộ nhớ O(1). Python dùng số nguyên độ dài tùy ý nên chi phí thực tế của phép cộng và kích thước mỗi số còn phụ thuộc số bit của kết quả.

**Giải pháp được chọn và lý do:** Chọn GP2 cho `prize_message` vì cùng bậc thời gian O(nk) nhưng bộ nhớ phụ thấp hơn, đo nhanh hơn và tránh giới hạn đệ quy. Kiểm thử độc lập cho thấy hai thông báo 40 chọn 20 và 300 chọn 150 hoàn thành tổng cộng khoảng 0.001690 giây khi cache thông báo rỗng, đạt giới hạn 2 giây trên máy đo. Kết quả 300 chọn 150 có 89 chữ số và hai giải pháp trả về cùng một số nguyên.

Giữ decorator `lru_cache(maxsize=None)` của `prize_message` từ mã khởi đầu. Độ phức tạp của mỗi lần tính thông báo mới như GP2 (cộng chi phí tạo chuỗi); bộ nhớ cache thông báo tích lũy theo số cặp đầu vào khác nhau, không nằm trong mảng dp của một lần tính.

## 6. Chạy tay

Ví dụ 5 hộp chọn 2. C(i,j) biểu diễn bài toán chọn j hộp trong i hộp. GP1 duyệt nhánh chọn hộp cuối trước; các dòng HIT dùng lại kết quả cũ.

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 0 | Gọi C(5,2) | Khởi tạo dp = [1,0,0] |
| 1 | C(4,1) = C(3,0) + C(3,1) | i=1, j=1: [1,1,0] |
| 2 | C(3,0) = 1 | i=2, j=2 rồi j=1: [1,2,1] |
| 3 | C(3,1) = C(2,0) + C(2,1) | i=3, j=2 rồi j=1: [1,3,3] |
| 4 | C(2,0) = 1 | i=4, j=2 rồi j=1: [1,4,6] |
| 5 | C(2,1) = C(1,0) + C(1,1) | i=5, j=2 rồi j=1: [1,5,10] |
| 6 | C(1,0) = 1; C(1,1) = 1 | Trả về dp[2] = 10 |
| 7 | Quay lui: C(2,1)=2, C(3,1)=3, C(4,1)=4 | Kết thúc |
| 8 | C(4,2) = C(3,1) + C(3,2) | — |
| 9 | C(3,1) = 3 (HIT) | — |
| 10 | C(3,2) = C(2,1) + C(2,2) | — |
| 11 | C(2,1) = 2 (HIT); C(2,2)=1 | — |
| 12 | Quay lui: C(3,2)=3, C(4,2)=6, C(5,2)=10 | — |

Cây lời gọi GP1:

```text
C(5,2)=10
├── C(4,1)=4
│   ├── C(3,0)=1
│   └── C(3,1)=3
│       ├── C(2,0)=1
│       └── C(2,1)=2
│           ├── C(1,0)=1
│           └── C(1,1)=1
└── C(4,2)=6
    ├── C(3,1)=3 [HIT]
    └── C(3,2)=3
        ├── C(2,1)=2 [HIT]
        └── C(2,2)=1
```

**Bài toán con bị tính lặp lại; tổng số lời gọi:**

- GP1: C(3,1) và C(2,1) được yêu cầu lại nhưng không tính lại nhờ bộ nhớ đệm. Có 13 lời gọi COUNT (11 miss, 2 hit), tương ứng `cache_info()` thực tế. Nếu không ghi nhớ, cây đầy đủ có 19 lời gọi. Độ sâu COUNT tối đa 5 trong ví dụ.
- GP2: không tính lại ô của cùng một trạng thái (i,j); tái sử dụng giá trị hàng trước. Có 9 lần cập nhật ô dp (1 + 2 + 2 + 2 + 2), không tính khởi tạo. Mảng chỉ có 3 phần tử. Cả hai giải pháp cho kết quả 10.

Kiểm thử: đã chạy `chon_qua.py` và đối chiếu 6 nhóm điều kiện với file kiểm tra gốc được đọc trên GitHub. Tất cả kiểm thử độc lập đạt; chưa chạy trực tiếp `kiem_tra.py` chính thức vì môi trường không tải được tệp. Đề yêu cầu AI-0, nên đây là bản tham khảo học tập; người học cần tự triển khai và đo lại trên máy của mình.
