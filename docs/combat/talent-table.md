# Combat — Bảng Thiên Phú (Talent)

> Chủ sở hữu: `combat-designer`. Thang **Thiên Phú** là thuộc tính NHÂN VẬT
> (roll/khai mở 1 lần, KHÔNG đổi theo cảnh giới R). File này chỉ định nghĩa
> **thang raw + hệ số combat `TalMult`** (gồm cấp đặc biệt Vô Hạn). **Công thức
> ghép nối vào stat** (`Stat_final = Stat_table × PhysMult × TalMult`), phần
> kiểm chứng balance và giả định chung nằm ở `full-stat-progression-table.md`
> (nơi 2 trục Thể Chất/Thiên Phú GẶP bảng stat). Thang Thể Chất →
> `physique-table.md`.
>
> **⚠️ MỌI SỐ ILLUSTRATIVE — cần playtest.** Founder tự bổ sung cấp mới tại đây
> mà không phải động vào bảng stat chính.

## Vì sao KHÔNG nhân thẳng raw vào stat (đã kiểm chứng số)
Nhân thẳng `Stat × TalRaw` phá vỡ hierarchy `Γ=1.40` ngay lập tức:

| Thiên phú | raw | Nhân thẳng = +? đại cảnh giới worth of stat |
|---|---|---|
| Hoàng | 1 | +0.00 |
| Địa | 4 | **+4.12** (≈ hơn địch 4 đại cảnh giới!) |
| Đạo | 512 | **+18.54** (hoàn toàn vô nghĩa) |

→ Một thiên tài Đạo cấp R1 sẽ nghiền nát Đạo Tôn R28. **Loại bỏ nhân thẳng.**
Dùng **mapping nén log2 có chặn trần** để thiên phú là *gia vị chiến thuật*
(tối đa ~1 đại cảnh giới ở cực hạn huyền thoại khi cộng Thể Chất), không phải
nút tắt cảnh giới.

## Bảng Thiên Phú: `TalMult = 1 + 0.027 × min(log₂(raw), 10)`

| Cấp | raw (founder) | TalMult | +% stat | ≈ đại cảnh giới |
|---|---|---|---|---|
| Hoàng | 1 | ×1.000 | +0.0% | 0.000 |
| Huyền | 2 | ×1.027 | +2.7% | 0.079 |
| Địa | 4 | ×1.054 | +5.4% | 0.156 |
| Thiên | 8 | ×1.081 | +8.1% | 0.231 |
| Hoang | 16 | ×1.108 | +10.8% | 0.305 |
| Hồng | 32 | ×1.135 | +13.5% | 0.376 |
| Trụ | 64 | ×1.162 | +16.2% | 0.446 |
| Vũ | 128 | ×1.189 | +18.9% | 0.514 |
| Quy Nhất | 256 | ×1.216 | +21.6% | 0.581 |
| Đạo cấp | 512 | ×1.243 | +24.3% | 0.646 |
| **Vô Hạn cấp** | *auto (xem dưới)* | *tiệm cận* ×1.270 | +27.0% | 0.709 |

> Thang raw {1,2,4,…,512} = **đầu vào founder** (gấp đôi mỗi cấp). `β=0.027` và
> trần `log₂≤10` là lựa chọn combat: nén để Đạo cấp chỉ +24.3% (≈0.65 đại cảnh
> giới) thay vì +18.5. Khoảng cách giữa 2 cấp liền kề ≈ +2.7% stat (≈ 0.7 tầng
> nhỏ) — cảm nhận được nhưng không áp đảo.

## Vô Hạn cấp — công thức tường minh
Founder: *"mỗi cảnh giới nhỏ (tầng) +1 điểm; mỗi cảnh giới lớn (đại cảnh giới)
×2"*. Định nghĩa raw tăng theo tiến độ nhân vật `(R,t)`:

```
VôHạnRaw(R,1) = 2 × ( VôHạnRaw(R−1,9) )          // đột phá đại cảnh giới: gấp đôi
VôHạnRaw(R,t) = VôHạnRaw(R,1) + (t − 1)           // trong 1 đại cảnh giới: mỗi tầng +1
VôHạnRaw(1,1) = 1                                  // mốc gốc

// Dạng đóng:  VôHạnRaw(R,t) = 9·2^(R−1) − 8 + (t−1)
TalMult_VôHạn(R,t) = 1 + 0.027 × min( log₂(VôHạnRaw(R,t)), 10 )   // CÙNG trần như Đạo cấp
```

**Kiểm tra không bùng nổ (đã chạy script):**

| (R,t) | raw | log₂ | TalMult combat | so với Đạo cấp (+24.3%) |
|---|---|---|---|---|
| R1 t1 | 1 | 0.00 | +0.0% | thấp hơn (mới khai mở) |
| R5 t1 | 256 | 8.00 | +21.6% | gần Quy Nhất |
| R10 t1 | 8 688 | 13.08 | **+27.0% (đụng trần)** | +2.7% |
| R28 t9 | 2.28e9 | 31.09 | +27.0% (trần) | +2.7% |

→ **Trong COMBAT**, Vô Hạn cấp chỉ nhỉnh hơn Đạo cấp **+2.7% stat** (nhờ trần
`log₂≤10`), KHÔNG bùng nổ. **Ưu thế thật của Vô Hạn nằm ở TIẾN ĐỘ** (raw tăng
vô hạn → tu luyện/đẩy tầng sâu nhanh mãi) — đó là domain
`cultivation-progression-designer`, không phải combat. Tách bạch sạch.

### Cách thêm cấp mới (quy ước cho founder)
1. Thêm 1 dòng: tên cấp + `raw` (thường gấp đôi cấp trước nếu theo nhịp hiện
   tại). `TalMult` tính tự động bằng công thức trên.
2. **Ràng buộc balance:** nếu thêm cấp > Đạo (raw > 512, ngoài Vô Hạn), phải
   re-check trần tổ hợp `PhysMult_max × TalMult_max` **không vượt ×1.40**
   (= 1 đại cảnh giới). Nếu vượt → hạ raw/`β` hoặc siết trần `log₂`, nếu không
   sẽ lật được chênh 1 bậc đại cảnh giới, phá hierarchy.

## Changelog
- **2026-11-30** — Tạo file. Tách "Bảng phụ B — Thiên Phú" (11 cấp + Vô Hạn +
  bảng kiểm tra không bùng nổ) từ `full-stat-progression-table.md` ra file
  riêng theo yêu cầu founder, để founder tự mở rộng thang Thiên Phú mà không
  phải đụng bảng stat chính (đúng tinh thần "mỗi file 1 domain, dễ refactor").
  Nội dung gốc thêm 2026-11-30: Thiên Phú là thuộc tính nhân vật (roll 1 lần,
  không theo R); dùng mapping nén log2 `TalMult = 1 + 0.027 × min(log₂(raw),10)`
  (bác nhân thẳng vì Đạo cấp nhân thẳng = +18.5 đại cảnh giới, phá hierarchy
  `Γ=1.40`); Vô Hạn cấp có công thức tường minh, combat tiệm cận Đạo +2.7%.
  Mọi số illustrative, cần playtest.
