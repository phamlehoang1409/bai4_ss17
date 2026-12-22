1. Dòng dem += 1 trong mã cũ đang đếm cái gì

- selection_sort_dem: đặt ngoài vòng trong nên đếm số lượt của vòng ngoài là n - 1.
- bubble_sort_dem: đặt trong if a[j] > a[j + 1] nên đếm số lần đổi chỗ.
- insertion_sort_dem: đặt trong thân while nên chỉ đếm số lần dịch phần tử, bỏ sót lần so sánh làm vòng dừng.

2. Chạy tay selection_sort_dem trên [12, 18, 25, 31, 40]

- Lượt i = 0: j chạy 1, 2, 3, 4 -> 4 lần so.
- Lượt i = 1: j chạy 2, 3, 4 -> 3 lần so.
- Lượt i = 2: j chạy 3, 4 -> 2 lần so.
- Lượt i = 3: j chạy 4 -> 1 lần so.
- Tổng số phép so sánh thật: 4 + 3 + 2 + 1 = 10.

3. Chạy tay bubble_sort_dem trên [12, 25, 18, 31, 40]

- Lượt i = 0: so cặp 12 và 25 không đổi; 25 và 18 đổi chỗ; 25 và 31 không đổi; 31 và 40 không đổi -> 4 lần so, 1 lần đổi.
- Lượt i = 1: so cặp 12 và 18 không đổi; 18 và 25 không đổi; 25 và 31 không đổi -> 3 lần so, 0 lần đổi, dừng sớm.
- Số phép so sánh thật: 7. Mã cũ báo: 1.

4. Chạy tay insertion_sort_dem trên [12, 25, 18, 31, 40]

- Lượt i = 1, key = 25: so 12 > 25 sai -> dừng vì a[j] <= key; mã cũ không đếm lần so này.
- Lượt i = 2, key = 18: so 25 > 18 đúng nên dịch; so 12 > 18 sai -> dừng vì a[j] <= key; mã cũ không đếm lần so 12 > 18.
- Lượt i = 3, key = 31: so 25 > 31 sai -> dừng vì a[j] <= key; mã cũ không đếm lần so này.
- Lượt i = 4, key = 40: so 31 > 40 sai -> dừng vì a[j] <= key; mã cũ không đếm lần so này.
- Số phép so sánh thật: 5. Mã cũ báo: 1.

5. Vì sao dòng xếp ngược của Bubble và Insertion trùng số đúng

- Trên list xếp ngược, mọi phép so sánh đều cho kết quả đúng.
- Bubble lần nào so cũng đổi chỗ; Insertion lần nào so cũng dịch và vòng chỉ dừng vì j < 0 chứ không dừng vì a[j] <= key.
- Vì vậy số lần đổi chỗ hoặc số lần dịch bằng đúng số phép so sánh là 10.

6. Bảng sau khi sửa và thuật toán nên dùng

- Đã xếp: Selection 10, Bubble 4, Insertion 4 -> nên dùng Insertion hoặc Bubble.
- Gần xếp xong: Selection 10, Bubble 7, Insertion 5 -> nên dùng Insertion.
- Xáo trộn: Selection 10, Bubble 9, Insertion 8 -> nên dùng Insertion.
- Xếp ngược: Selection 10, Bubble 10, Insertion 10 -> cả ba cùng số phép so sánh; Selection ít đổi chỗ nhất.

7. Nếu đếm cả điều kiện j >= 0 trong Insertion sort

- Khi đã xếp: mỗi lượt kiểm tra j >= 0 đúng 1 lần nên số đếm tăng gấp đôi thành 2n - 2. Khi gấp đôi n, số đếm vẫn gấp khoảng 2 lần.
- Khi xếp ngược: mỗi lượt i có i lần j >= 0 đúng, 1 lần j >= 0 sai và i lần so a[j] > key nên tổng là n^2 - 1. Khi gấp đôi n, số đếm vẫn gấp khoảng 4 lần.
- Kết luận về tốc độ tăng khi gấp đôi n không đổi.

8. Bốn bộ dữ liệu thử và số đếm mong đợi

1. List rỗng []: Selection 0, Bubble 0, Insertion 0.
2. Một phần tử [7]: Selection 0, Bubble 0, Insertion 0.
3. 100 phần tử đã xếp từ 0 đến 99: Selection 4950, Bubble 99, Insertion 99.
4. 100 phần tử xếp ngược từ 99 đến 0: Selection 4950, Bubble 4950, Insertion 4950.
