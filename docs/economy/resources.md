# Tài Nguyên Đột Phá — Path Luyện Khí — Economy Design (Mục A)

> Chủ sở hữu: `game-economy-designer`. Neo vào GDD `docs/progression/core-loop-and-realms.md`
> (sở hữu đường cong EXP/tốc độ tu luyện/SỐ LƯỢNG tài nguyên) và lore
> `lore/01-realms-lore.md` (tên cảnh giới + khái niệm Cơ Duyên).
>
> **Phạm vi lượt này:** CHỈ Mục A (Resource Economy) cho **tài nguyên đột phá cơ bản** của
> path **Luyện Khí**, + trả lời **ECON-2** (hộ đạo/bảo mệnh) và **ECON-6** (Cơ Duyên).
> **CHƯA làm:** gacha, IAP, VIP, ads, reroll Thể Chất/Thiên Phú, nhân rộng đa path (ECON-7)
> — xem Mục 6.
>
> **⚠️ MỌI SỐ ILLUSTRATIVE — cần simulation (SIM-1/SIM-3) trước khi lock.** Đường cong EXP,
> `Cost_độtphá(R)`, `P_success(R)`, Giới-boost `G` là **số của progression** (tôi KHÔNG đổi,
> chỉ tiêu thụ làm input); đóng góp của tôi là **faucet (tốc độ tích luỹ) + sink + quy tắc
> tiêu hao + định nghĩa Cơ Duyên/hộ đạo**.

---

## Giả định đầu vào

- **Platform / target market:** Mobile-first (GDD ASSUMP-6), thị trường VN. **Chưa xác nhận
  chính thức** — xem Câu hỏi mở.
- **Mô hình kinh doanh mục tiêu:** ❓ **CHƯA CÓ INPUT** (mass-market / whale-focused / hybrid).
  → Vì vậy lượt này **KHÔNG định giá tiền thật** cho hộ đạo/Cơ Duyên; chỉ thiết kế **cơ chế +
  nguồn farm F2P + trần P2W tương đối**. Định giá VNĐ chờ founder (Câu hỏi mở).
- **Target ARPU/ARPPU:** chưa có — chưa cần cho Mục A.
- **Input progression đã chốt (tiêu thụ, không sửa):**
  - `Cost_độtphá(R) = C0 × D^(R−1)`, `C0=10`, `D=2.2` — **số đơn vị** tài nguyên đột phá cần
    cho đột phá **đại** cảnh giới R→R+1 (tiểu cảnh giới miễn phí tài nguyên).
  - `Base(R)=100×3.2^(R−1)`; tổng EXP đi hết 1 đại cảnh giới ≈ `Base(R)×21.6`.
  - `Rate_online(R)=200×2.6^(R−1)×G^(g−1)`, `G=2.0`, offline=50%, cap 12h.
  - `P_success(R)=clamp(0.95−0.05×(R−1), 0.55, 0.95)`; cổng phi thăng −10 điểm %; thất bại =
    tẩu hoả −20% exp tầng, **KHÔNG rớt cảnh giới**.
  - Cổng phi thăng tại R4/8/12/16/20/24 (cost ×1.5 phụ phí).
  - Tầng sâu bonus: `ActualBonus = Min(e) + CoDuyen_roll × (Max(e)−Min(e))`, `CoDuyen_roll∈[0,1]`.
- **Nguồn benchmark tham khảo:** chưa dùng web lượt này (số liệu nội bộ, suy ra từ đường cong
  progression đã chốt). Benchmark giá IAP/tỉ lệ gacha sẽ tra khi làm Mục C.

---

## 1. Bảng kinh tế tài nguyên

| Tài nguyên | Loại | Nguồn thu (source) | Nơi tiêu (sink) | Rủi ro lạm phát/chết |
|---|---|---|---|---|
| **Linh Nguyên Đột Phá** (ĐP) *(placeholder — chờ `xianxia-narrative-writer` đặt tên)* | Tiêu hao, farm-được (soft-adjacent, **KHÔNG** mua bằng tiền thật ở bản đầu) | **Idle** tích luỹ liên tục (online + offline 50%, cap 12h) — CÙNG tick với EXP; **Active** bổ sung: Thí Luyện/first-time-clear, daily task | Tiêu khi đột phá đại cảnh giới (sink chính); hao 1 phần khi tẩu hoả | Thấp — tiêu ngay mỗi mốc; không tích trữ dài (anti-dead) |
| **Hộ Đạo Phù** (bảo mệnh — ECON-2) *(placeholder tên)* | Tiêu hao hiếm | Thí Luyện khó, event, milestone phi thăng; *(IAP sau)* | Dùng/đốt khi chống phạt tẩu hoả | Trung bình — cần cap drop để không "miễn nhiễm thất bại" |
| **Định Tâm Đan** (tăng tỉ lệ đột phá — ECON-2) *(placeholder tên)* | Tiêu hao hiếm | Daily, event, Thí Luyện; *(IAP sau)* | Dùng 1 lần/đột phá, +điểm % thành công (có trần) | Trung bình — trần cộng dồn |
| **Khí Vận điểm** (Cơ Duyên — ECON-6) *(placeholder tên)* | Stat tích luỹ (KHÔNG tiêu hao trực tiếp, **KHÔNG** mua bằng tiền thật) | Thí Luyện, kỳ ngộ/event, first-time-clear, daily | "Tiêu" ẩn: nâng kỳ vọng `CoDuyen_roll` khi đột phá tầng sâu | Thấp — ảnh hưởng phân phối, không phải currency giao dịch |

> Chú thích "placeholder tên": mọi tên trên là **nhãn kỹ thuật**, chờ `xianxia-narrative-writer`
> (LORE — mạch "đan dược/linh nguyên/khí vận") đặt tên chính thức. Tôi chỉ chốt **vai trò kinh tế**.

---

## 2. Thiết kế tài nguyên đột phá cơ bản — "Linh Nguyên Đột Phá" (ĐP)

### 2.1. Bản chất & nguyên tắc "taste" (1 idle loop, 2 đầu ra)

ĐP **không** có đường cong tích luỹ riêng tách rời EXP. Thay vào đó, **cùng một tick tu luyện
idle sinh đồng thời EXP và ĐP** — dùng lại đúng knob `S`, `G`, cap 12h của progression. Lý do
(CLAUDE.md #1): tránh "trường hợp đặc biệt" phải cân 2 đường cong lệch pha; chỉ cần 1 hệ số tỉ
lệ. Hệ quả: **tỉ lệ ĐP:EXP bất biến theo uptime người chơi** → dù casual hay hardcore, ĐP luôn
giữ đúng quan hệ pha với EXP.

### 2.2. SỐ LƯỢNG cần (của progression — tiêu thụ)

`Cost_độtphá(R) = 10 × 2.2^(R−1)` đơn vị; cổng phi thăng (R4/8/12/16/20/24) ×1.5.

### 2.3. Faucet idle (ĐÓNG GÓP CỦA TÔI)

Mục tiêu progression đặt ra (ECON-1): thời gian tích đủ ĐP ≈ **50–100%** thời gian tu đủ EXP
của cảnh giới đó, **không tạo wall song song**. Tôi chốt **target = 0.70 × Time_exp(R)** cho
đột phá thường, và để cổng phi thăng rơi vào ~1.05× (nặng tay có chủ đích, không phải wall).

Faucet pin theo đúng cấu trúc đó, viết dạng đóng (dùng lại Giới-boost `G=2`):

```
Faucet_idle(R) = F0 × r_ĐP^(R−1) × G^(g−1)       [đơn vị ĐP / giờ online-tương-đương]
  F0 = 1.32 ,  r_ĐP ≈ 1.79 ,  G = 2.0 ,  g = Giới của R

// Nguồn gốc: Faucet_idle(R) = Cost_độtphá(R) / ( 0.70 × Time_exp(R) )
//   với Time_exp(R) = Base(R)×21.6 / Rate_online(R)
// offline = 50% faucet, cap 12h — y hệt EXP idle.
```

**Phân nguồn (ĐP không chỉ idle):**
- **Idle (chủ lực):** lấp đủ ĐP trong ~0.70× thời gian grind EXP → **người chơi F2P idle thuần
  KHÔNG bao giờ bị ĐP chặn** (EXP luôn là wall đến sau). Đây là cam kết công bằng F2P.
- **Active (tăng tốc):** Thí Luyện / first-time-clear / daily nhả thêm ĐP → người chơi tích cực
  "đầy tank" SỚM hơn EXP, biến các phút active thành giá trị thật (đề xuất active đóng góp
  ~20–40% tổng ĐP cho người chơi năng động — chốt số qua SIM-3/playtest).

### 2.4. Sink & quy tắc tiêu hao (ĐÓNG GÓP CỦA TÔI)

- **Đột phá THÀNH CÔNG:** tiêu **100%** `Cost_độtphá(R)`.
- **Đột phá THẤT BẠI (tẩu hoả):** tiêu **30%** (đề xuất) — "linh nguyên tán loạn", cộng thêm
  phạt −20% exp tầng (của progression). Lý do chọn 30% thay vì 0% hay 100%:
  - 0% → thất bại gần như miễn phí (chỉ mất exp), tank đầy nguyên, spam retry → ĐP thành vô
    nghĩa ở R cao (P_fail tới 45%).
  - 100% → phạt chồng phạt, mỗi lần fail phải chờ refill ~0.7× realm-time; với P_fail 45% kỳ
    vọng ~2 lần thử = quá brutal cho F2P (vi phạm tinh thần anti-rage-quit của GDD).
  - 30% → có sink thật (chống lạm phát ĐP) + có "đau" nhẹ, nhưng refill nhanh (~0.21× realm-time)
    → không phá buổi chơi.
  > ⚠️ **Cần `cultivation-progression-designer` xác nhận:** GDD định phạt thất bại = −20% exp.
  > Thêm "hao 30% ĐP" là **sink kinh tế tôi đề xuất**, chưa có trong GDD. Nếu progression muốn
  > giữ nguyên "chỉ phạt exp" → set mức hao = 0% và tôi sẽ cân lại pacing (khả năng phải cho
  > tiêu 100% on-attempt để ĐP còn ý nghĩa). Đây là điểm giao domain, không tự quyết một mình.

---

## 3. ECON-2 — Hộ đạo / bảo mệnh (TRẢ LỜI CỤ THỂ)

**Quyết định: CÓ tồn tại, 2 món, farm-được, có TRẦN để không phá drama tu tiên.**

| Món (placeholder) | Hiệu ứng | Quy tắc & trần | Nguồn F2P | Monetize? |
|---|---|---|---|---|
| **Hộ Đạo Phù** | Khi đột phá THẤT BẠI: **vô hiệu hoá phạt** (giữ nguyên exp + hoàn ĐP đã hao). Chỉ kích hoạt khi fail. | 1 phù/đột phá; **KHÔNG** nâng tỉ lệ thành công (chỉ bảo hiểm hậu quả). | Thí Luyện khó, event, thưởng mốc phi thăng | Để sau (xem M.6) — nếu bán, **phải vẫn farm được** |
| **Định Tâm Đan** | **+điểm % tỉ lệ thành công** cho 1 lần đột phá. | Đề xuất **+10 điểm %/đan**, cộng dồn **trần +15 điểm %**; **luôn chừa ≥5% rủi ro** (không bao giờ ép P_success=100%). | Daily, event, Thí Luyện | Để sau — trần giữ nguyên dù mua |

**Trần P2W cho hộ đạo (tương đối, chưa cần tiền):**
- Món hộ đạo bán ra chỉ **giảm lãng phí/chờ đợi** (bảo hiểm thất bại, +tỉ lệ có trần), **KHÔNG**
  mở sức mạnh độc quyền: người F2P rốt cuộc **vẫn tới đúng cảnh giới đó** (tỉ lệ thành công đã
  ≥55%, thất bại không rớt cảnh giới) — chỉ chậm hơn và "đau" hơn vài lần.
- → Định vị đúng: **"trả tiền để bớt bực/bớt chờ", KHÔNG phải "trả tiền để mạnh hơn người không trả".**
- Trần cứng: Định Tâm Đan **không đưa P_success lên 100%** → kể cả whale vẫn có xác suất tẩu hoả
  ở R cao (giữ cao trào). Hộ Đạo Phù không nâng tỉ lệ → không biến đột phá thành "bấm là qua".

---

## 4. ECON-6 — "Cơ Duyên / Khí Vận" (TRẢ LỜI CỤ THỂ)

GDD hỏi: Cơ Duyên là random thuần (a) hay tài nguyên tích luỹ (b)? **Quyết định: PHƯƠNG ÁN
HYBRID (b có kiểm soát) — farm-leaning, KHÔNG mua bằng tiền thật ở bản đầu.**

- **Nền tảng vẫn là ngẫu nhiên** (giữ "kỳ ngộ/vận số", đúng lore `lore/01-realms-lore.md` mục C).
- **"Khí Vận điểm"** (stat tích luỹ, farm F2P) **nâng KỲ VỌNG của roll**, không ép được max.
  Công thức đề xuất (clean, bounded, đơn điệu tăng):

```
CoDuyen_roll = U^( 1 / (1 + c) )        U ~ Uniform[0,1]
  c = f(Khí Vận tích luỹ) ,  c ∈ [0, c_max] ,  đề xuất c_max = 3

E[roll]:  c=0 → 0.50   (chưa farm, thuần vận)
          c=1 → 0.67
          c=3 → 0.80   (Khí Vận tối đa — vẫn CÒN variance, KHÔNG chạm 1.0)
```

→ Tầng sâu định **range** `[Min(e), Max(e)]` (của progression); Khí Vận kéo **điểm rơi kỳ vọng**
từ giữa range (50%) lên tối đa ~80% range. Người đen vẫn có thể trúng cao, người farm nhiều vẫn
có thể "nghịch duyên" trúng thấp → giữ đúng chất tu tiên.

**Nguồn Khí Vận (F2P-earnable, KHÔNG hard-currency):** Thí Luyện, kỳ ngộ/event ngẫu nhiên,
first-time-clear, daily. Đề xuất Khí Vận **tiêu hao khi đột phá tầng sâu** (reset 1 phần sau mỗi
lần "hái" cơ duyên) để tạo vòng farm→dùng→farm, tránh tích tụ tới c_max rồi "chết".

**Trần P2W cho Cơ Duyên (quan trọng — đây là cơ chế chữ ký):**
- **KHÔNG bán Khí Vận bằng tiền thật ở bản đầu.** Lý do đạo đức: "mua vận trời" là P2W trực tiếp
  lên phần thưởng tiềm năng, phá cảm giác kỳ ngộ và dễ bị xem là predatory. Nếu founder muốn
  monetize sau, chỉ qua **rewarded-ad / vật phẩm farm-được có cap/ngày**, và `c` vẫn chặn ở
  `c_max` (variance không bao giờ biến mất) — xem Câu hỏi mở.
- Vì `c_max` chặn kỳ vọng ở 0.80 range chứ không phải 1.0, **không có đường nào "mua chắc trần
  bonus"** → F2P tích sâu + may mắn vẫn vượt được whale Khí Vận cao + đen. Đây là trần P2W cứng
  theo cơ chế, không phụ thuộc giá.

> ⚠️ Cần `cultivation-progression-designer` xác nhận: hàm `U^(1/(1+c))` ăn khớp SIM-6 (kiểm
> variance). Cần `combat-designer` (CB-7) ánh xạ ActualBonus → stat sao cho biên độ cảm nhận được.

---

## 5. Back-of-envelope (bắt buộc — CLAUDE.md #7)

Mốc R1 (đầu), R10 (giữa, trong R9–12 Tiên Giới g=3), R20 (cổng phi thăng Hỗn Độn→Hồng Mông, g=5).
Đơn vị giờ = **online-tương-đương** (tỉ lệ ĐP:EXP bất biến theo uptime nên calendar-time không
đổi kết luận). `Time_exp(R) = Base(R)×21.6 / Rate_online(R)`.

| R | Giới g | Cost ĐP (số đơn vị) | Faucet idle (ĐP/h) | Time_exp realm (h) | Fill ĐP idle (h) | Fill / Time_exp |
|---|---|---|---|---|---|---|
| 1 | 1 | 10 | 1,32 | 10,8 | 7,6 | **0,70** (thường) |
| 4 (cổng) | 1 | 160 (×1,5) | 7,53 | 20,1 | 21,2 | **1,05** (phi thăng) |
| 10 | 3 | 12 073 | 986 | 17,5 | 12,2 | **0,70** (thường) |
| 20 (cổng) | 5 | 47,7 triệu (×1,5) | 1,30 triệu | 34,8 | 36,7 | **1,05** (phi thăng) |

**Diễn giải nhịp:**
- **Không có wall tài nguyên:** mọi mốc thường, ĐP đầy ở 0,70× thời gian grind EXP → EXP luôn là
  ràng buộc đến sau, ĐP không bao giờ chặn F2P. Đúng yêu cầu ECON-1.
- **Cổng phi thăng "nặng" có kiểm soát:** 1,05× — người chơi idle thuần phải chờ ĐP nhỉnh hơn
  EXP một chút (~vài giờ online-tương-đương) → cảm giác "chuẩn bị độ kiếp", KHÔNG phải tường cứng.
  Người active top-up ĐP sẽ xoá luôn khoảng chênh này → active có giá trị rõ ở đúng cao trào.
- **Thất bại:** R10 P_fail=45% (chưa hộ đạo). Hao 30% ĐP mỗi fail = refill ~0,21× realm-time
  (~3,7h online-tương-đương) + −20% exp tầng. Kỳ vọng ~1,8 lần thử ⇒ "đau nhẹ, không phá buổi".
  (Cần SIM-3 xác nhận trung bình ≤3–4 fail/core arc như progression đặt.)

> Mọi số là illustrative; **chưa chạy SIM**. Các hằng `F0=1,32 / r_ĐP=1,79` bám theo `C0/D/M/S/G`
> hiện tại của GDD — nếu SIM-1 chỉnh `M,S,G` (cảnh báo re-sim của progression), **phải tính lại
> F0/r_ĐP** (chúng là hàm dẫn xuất, không phải số độc lập).

---

## 6. Đánh giá rủi ro & đạo đức monetization

- **Đã rà:** không giấu tỉ lệ (Cơ Duyên/đột phá công khai công thức); không FOMO giả; không P2W
  vô hạn (trần cơ chế: Định Tâm Đan không ép 100%, Khí Vận `c_max` chặn kỳ vọng 0.80, hộ đạo chỉ
  bảo hiểm chứ không mở power).
- **Safeguard đã gắn:** (1) ĐP farm-được hoàn toàn, idle ≤0,70× EXP-time → F2P không bị gate;
  (2) Khí Vận & ĐP **không bán hard-currency** ở bản đầu; (3) hộ đạo luôn farm được dù sau này có
  bán; (4) trần P2W tương đối: tiền chỉ mua "bớt chờ/bớt bực", F2P vẫn tới cùng cảnh giới.
- **Rủi ro còn mở:** chưa có mô hình kinh doanh → chưa thể chốt trần P2W tuyệt đối theo tiền
  (ví dụ "whale mạnh hơn F2P tối đa X% sau Y ngày"). Cần founder (Câu hỏi mở).

---

## 7. Chuyển tiếp phạm vi khác / lượt sau

- **Thuộc `cultivation-progression-designer` (cần xác nhận giao điểm):** (a) quy tắc hao 30% ĐP
  khi tẩu hoả có ăn khớp phạt −20% exp của GDD không (M.2.4); (b) hàm `U^(1/(1+c))` cho SIM-6.
- **Thuộc `combat-designer`:** CB-7 — ánh xạ `ActualBonus` (điểm rơi Cơ Duyên) → stat combat.
- **Thuộc `xianxia-narrative-writer`:** đặt tên chính thức cho ĐP / Hộ Đạo Phù / Định Tâm Đan /
  "Khí Vận điểm" (mạch đan dược + khí vận, ăn với lore Cơ Duyên đã có).
- **Economy — LƯỢT SAU (chưa làm):**
  - Mục B/C/D: gacha, IAP (starter/growth fund/monthly card), VIP, ads, battle pass, daily
    reward value, event economy. → **chờ mô hình kinh doanh** (Câu hỏi mở) rồi mới định giá VNĐ.
  - **Reroll Thể Chất/Thiên Phú** (`full-stat-progression-table.md` giao cho economy: tỉ lệ ra
    mỗi cấp + reroll bằng tài nguyên) — chưa làm; là trục tiêu tài nguyên/monetize, cần mô hình
    kinh doanh để đặt trần P2W (whale không được "mua" Tiên Thiên/Đạo cấp dễ dàng).
  - **ECON-7 (đa path):** nhân rộng mô hình ĐP cho Luyện Thể/Ma Pháp/Dị Nhân + cân tốc độ tích
    luỹ khi chia nguồn lực multi-path — chờ các path được build (Roadmap) + chốt khẩu vị giới hạn
    tốc độ idle multi-path (progression đang để mở).
  - **ECON-3/ECON-4:** giá trị thưởng Thí Luyện/first-time-clear & thưởng mốc phi thăng — làm
    cùng khi thiết kế daily/event economy.

---

## Câu hỏi mở / cần founder xác nhận

1. **Mô hình kinh doanh? (CHẶN định giá)** mass-market (nghiêng ads + gói rẻ nhiều) / whale-focused
   (gacha + gói nặng) / hybrid? → Quyết trần P2W tuyệt đối, có monetize hộ đạo/Cơ Duyên hay không,
   và toàn bộ giá VNĐ ở Mục C.
2. **Platform chính thức:** mobile-first (giả định theo ASSUMP-6) có đúng không? Nếu có PC/web sớm,
   nhịp idle + cap offline đổi → faucet ĐP phải re-tune.
3. **Cơ Duyên có được monetize sau không, và tới mức nào?** Khuyến nghị của tôi: KHÔNG bán
   hard-currency (giữ chống P2W cơ chế chữ ký); tối đa chỉ rewarded-ad/vật phẩm farm-cap. Cần
   founder đồng ý khẩu vị này trước khi tôi thiết kế Mục C.
4. **Giao điểm với progression:** chấp nhận "hao 30% ĐP khi tẩu hoả" (sink) không, hay giữ nguyên
   GDD "chỉ phạt exp"? (Ảnh hưởng ĐP có ý nghĩa hay không ở R cao.)

---

## Changelog
- **2026-12-03** — Tạo file, khởi động domain economy. Thiết kế **tài nguyên đột phá cơ bản**
  "Linh Nguyên Đột Phá" cho path Luyện Khí: faucet idle dạng đóng `F0×r_ĐP^(R−1)×G^(g−1)` pin
  theo `Cost_độtphá(R)` của GDD ở 0,70× Time_exp (1,05× tại cổng phi thăng), + nguồn active;
  quy tắc tiêu hao (100% success / 30% fail — flag progression xác nhận). Trả lời **ECON-2**
  (Hộ Đạo Phù + Định Tâm Đan, có trần, farm-được) và **ECON-6** (Cơ Duyên hybrid, Khí Vận nâng
  kỳ vọng roll qua `U^(1/(1+c))`, `c_max=3`, không bán hard-currency). Back-of-envelope R1/R4/
  R10/R20. Hoãn gacha/IAP/VIP/ads/reroll/ECON-7 chờ mô hình kinh doanh. Mọi số illustrative.
