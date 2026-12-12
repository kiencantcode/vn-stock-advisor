# Đăng ký trước: theo dõi thật cách chia 70% quỹ + 30% tín hiệu

Viết ngày 12/12/2026, khi sổ mới có 10 phiên (từ 27/11/2026). Luật dưới đây không sửa sau khi xem kết quả.

## Cách làm (giống V9 B2)
- **70% tiền: quỹ E1VFVN30.** Mua khi bắt đầu và giữ luôn. Không bán vì thị trường xấu.
- **30% tiền: theo tín hiệu MUA/BÁN** (luật V7 M4-E, `advisor/signals.py`, không đổi):
  - MUA một mã khi đủ cả 7 điều kiện. Mỗi mã 1/6 phần 30%, tức khoảng 5% tổng tiền. Tối đa 6 mã.
  - BÁN khi mã đã giữ ít nhất 20 phiên và mất một điều kiện.
  - Tiền chưa dùng: thị trường khỏe thì mua quỹ E1VFVN30, thị trường yếu thì bán quỹ và để tiền mặt.
  - Lệnh ATC ở phiên kế tiếp. Không mua mã đang ở giá trần, không bán mã đang ở giá sàn.
- **Chia lại 70/30 ở phiên đầu mỗi tháng**, giá đóng cửa, phí 0,15% trên phần tiền chuyển.
  - Kiểm định V9 chia lại ở phiên cuối tháng. Ở đây lệch một phiên để làm được bằng tay sau khi cập nhật buổi tối.

## Cách chấm
- Sổ: `advisor/mix.py`, dựng lại từ sổ tín hiệu, chỉ lấy bản ghi lưu trước 9:00 phiên kế tiếp. Bắt đầu 27/11/2026.
- **Mốc chấm chính: 120 phiên** (khoảng giữa tháng 6/2027). Mốc phụ: 250 phiên (khoảng 12/2027).
- **Đạt (giữ cách 70/30)** khi cả hai điều sau đúng:
  1. Lời của 70/30 ≥ lời của chỉ quỹ − 1,5 điểm % (với 120 phiên) hoặc − 3 điểm % (với 250 phiên).
  2. Mức giảm nặng nhất của 70/30 không sâu hơn của chỉ quỹ.
- **Không đạt: chuyển sang 100% quỹ.**

## Giới hạn
- 6 tháng hay 1 năm không đủ để chứng minh 70/30 tốt hơn quỹ.
  - Luật này chỉ để bắt lỗi rõ ràng: 70/30 thua quỹ nhiều, hoặc không giảm được rủi ro.
- Phần tín hiệu được chọn sau khi đã xem dữ liệu 2019–2026, nên số kiểm định quá khứ (15,3% mỗi năm) đẹp hơn thực tế.
