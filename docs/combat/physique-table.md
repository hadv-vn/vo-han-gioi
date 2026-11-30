# Combat — Bảng Thể Chất (Physique)

> Chủ sở hữu: `combat-designer`. Thang **Thể Chất** là thuộc tính NHÂN VẬT
> (roll/khai mở 1 lần, KHÔNG đổi theo cảnh giới R). File này chỉ định nghĩa
> **thang raw + hệ số combat `PhysMult`**; **công thức ghép nối vào stat**
> (`Stat_final = Stat_table × PhysMult × TalMult`), phần kiểm chứng balance và
> giả định chung nằm ở `full-stat-progression-table.md` (nơi 2 trục Thể
> Chất/Thiên Phú GẶP bảng stat). Thang Thiên Phú → `talent-table.md`.
>
> **⚠️ MỌI SỐ ILLUSTRATIVE — cần playtest.** Founder tự bổ sung loại mới tại
> đây mà không phải động vào bảng stat chính.

## Vì sao KHÔNG nhân thẳng raw vào stat
Nhân thẳng `Stat × PhysRaw` phá vỡ hierarchy `Γ=1.40`. Dùng **mapping nén
log₂** để thể chất là *gia vị chiến thuật* (tối đa < 1 đại cảnh giới), không
phải nút tắt cảnh giới. Xem phân tích đầy đủ (gồm ví dụ Thiên Phú nhân thẳng =
+18.5 đại cảnh giới) ở `full-stat-progression-table.md`.

## Bảng Thể Chất: `PhysMult = 1 + 0.06 × log₂(raw)`

| Thể chất | raw (founder) | PhysMult | +% stat | ≈ đại cảnh giới |
|---|---|---|---|---|
| Phàm Thể | 1.0 | ×1.000 | +0.0% | 0.000 |
| Linh Thể | 3.0 | ×1.095 | +9.5% | 0.270 |
| Tiên Thiên Linh Thể | 5.0 | ×1.139 | +13.9% | 0.388 |
| *(các loại khác)* | *chờ founder* | — | — | *chờ bổ sung* |

> Chỉ định nghĩa đúng 3 loại founder cho. **Không suy diễn thêm loại** (2 mốc
> 3.0/5.0 không đủ để nội suy một thang đáng tin — chờ founder liệt kê đủ rồi
> gán raw; công thức log2 sẽ tự áp). Raw ∈ {1,3,5} là **đầu vào founder**, chỉ
> `β=0.06` là lựa chọn của combat (chặn Tiên Thiên ở +13.9% ≈ 0.39 đại cảnh giới).

### Cách thêm loại mới (quy ước cho founder)
1. Thêm 1 dòng: tên loại + `raw` (số founder chọn, thường ≥ loại đã có nếu
   mạnh hơn). `PhysMult` tính tự động bằng công thức trên.
2. **Ràng buộc balance:** sau khi thêm, kiểm tra trần tổ hợp `PhysMult_max ×
   TalMult_max` (thang Thiên Phú ở `talent-table.md`) **không vượt ×1.40**
   (= 1 đại cảnh giới). Nếu vượt → hạ raw hoặc hạ `β`, nếu không sẽ lật được
   chênh 1 bậc đại cảnh giới, phá hierarchy.

## Changelog
- **2026-11-30** — Tạo file. Tách "Bảng phụ A — Thể Chất" từ
  `full-stat-progression-table.md` ra file riêng theo yêu cầu founder, để
  founder tự mở rộng thang Thể Chất mà không phải đụng bảng stat chính (đúng
  tinh thần "mỗi file 1 domain, dễ refactor"). Nội dung gốc thêm 2026-11-30:
  Thể Chất/Thiên Phú là thuộc tính nhân vật (roll 1 lần, không theo R); dùng
  mapping nén log2 `PhysMult = 1 + 0.06 × log₂(raw)` (bác nhân thẳng vì phá
  hierarchy `Γ=1.40`). Mọi số illustrative, cần playtest.
