# Combat — Bảng Chỉ Số Nhân Vật (Character Stat Sheet) — Path LUYỆN KHÍ

> Chủ sở hữu: `combat-designer`. Neo GDD `docs/progression/core-loop-and-realms.md`, lore `lore/01-realms-lore.md`,
> công thức `docs/combat/damage-formula.md`.
> **⚠️ MỌI SỐ ILLUSTRATIVE — cần playtest.** File này làm **RÕ "base" cụ thể** cho công thức
> `Stat = base × 1.40^PL` đã có (KHÔNG đổi công thức scaling), để founder nhìn **số thật** mà góp ý.
> Viết theo yêu cầu founder (2026-11-29) trước khi chốt câu hỏi ladder-inversion.
>
> **Cập nhật khẩu vị combat (founder 2026-11-29):** combat chuyển sang **HIGH-VARIANCE** (crit/variance
> cao, cho phép lội ngược dòng — xem crit/variance mới ở dưới & `balance-sheet.md`).

---

## 1. Công thức tổng cho mọi chỉ số scale theo cảnh giới

```
Stat_final = Base_trungtính × Flavor_LK × Γ^PL(R,t) × (1 + CơDuyên_share) × (1 + Σ Trang_bị)

PL(R,t) = (R−1) + (t_eff−1)/9        // Power Level liên tục ; t_eff = min(t, 9) — xem §5.5
                                      // (tầng sâu 10..36 KHÔNG tăng PL liên tục; thưởng ở lúc đột phá)
Γ = 1.40  (HP/ATK/DEF/MP) ; Γ_spd = Γ_acc = 1.05 (SPD/ACC/DODGE scale chậm)
```

- **Base_trungtính:** giá trị gốc R1 t1 của một nhân vật "trung tính" (dùng chung mọi path để so sánh).
- **Flavor_LK:** hệ số bản sắc Luyện Khí (thiên linh lực/sát thương, HP thấp — xem §2).
- **CơDuyên_share:** bonus 1 lần khi đột phá có nén tầng sâu (CB-7) — chỉ ATK full, HP/DEF ×0.3 (§4).
- **Σ Trang_bị:** CHỖ TRỐNG cho hệ thống trang bị/pháp bảo tương lai (mặc định 0 ở bảng "trần trụi" này).
  Economy/itemization định nghĩa nguồn & độ lớn trang bị sau.

**Lưu ý loại chỉ số:**
- **Nhóm scale theo cảnh giới** (HP, ATK, DEF, MP, SPD, ACC, DODGE): nhân `Γ^PL` — giá trị tuyệt đối lớn dần.
- **Nhóm % (tỉ lệ)** (Crit Rate, Crit DMG, Kháng Ngũ Hành, % hồi MP): **KHÔNG nhân Γ^PL**. Là tỉ lệ, chỉ
  tăng qua **trang bị/công pháp**, có **trần (cap)**. Giữ % ngoài scaling cảnh giới để tránh "crit 100%
  tự nhiên ở cảnh giới cao" làm phẳng hoá combat.

---

## 2. Hồ sơ bản sắc Luyện Khí (Flavor_LK) — CB-5

| Chỉ số | Base trung tính (R1 t1) | ×Flavor_LK | **Base Luyện Khí (R1 t1)** | Vai trò |
|---|---|---|---|---|
| HP (Sinh Lực) | 1000 | ×0.85 | **850** | máu — Luyện Khí "giấy", phải né/shield |
| ATK (Linh Công) | 100 | ×1.15 | **115** | sát thương kỹ năng — **stat chủ lực** |
| DEF (Linh Kháng) | 50 | ×0.90 | **45** | giảm sát thương (DR, damage-formula §2) |
| MP (Linh Lực max) | 100 | ×1.20 | **120** | tài nguyên skill — path dùng nhiều skill |
| SPD (Thân Pháp) | 100 | ×1.10 | **110** | thứ tự lượt, tầm xa ra đòn sớm |
| ACC (Chính Xác) | 100 | ×1.00 | **100** | tỉ lệ trúng (damage-formula §3) |
| DODGE (Né Tránh) | 100 | ×1.00 | **100** | tỉ lệ né |

---

## 3. Chỉ số dạng % (không scale theo cảnh giới) — giá trị base & trần

| Chỉ số | Base | Trần (cap) đề xuất | Nguồn tăng | Ghi chú |
|---|---|---|---|---|
| **Crit Rate** (Chí Mạng) | **18 %** | 100 % (vượt → +Crit DMG) | trang bị/công pháp | **TĂNG từ 5%** theo khẩu vị high-variance |
| **Crit DMG** (Bạo Thương) | **×2.20 (+120 %)** | trần mềm ×3.0 | trang bị | **TĂNG từ ×1.5** |
| **Kháng Ngũ Hành** (per hệ) | 0 % | 50 % (chống "miễn thương" hệ) | trang bị | giảm sát thương hệ tương ứng; capped |
| Hồi MP/lượt | 12 % MP max | — | công pháp | nền nhịp skill |
| Hồi MP khi đánh thường | 8 % MP max | — | — | thưởng "sạc" giữa combo |
| Né trần/sàn trúng | trúng ∈ [55 %, 99 %] | cứng | — | chống miss/hit tuyệt đối |

> Quy tắc Crit Rate > 100 %: phần vượt chuyển **+2 % Crit DMG / 1 % crit thừa** (damage-formula §4).

---

## 4. CơDuyên_share (CB-7) — cộng vào chỉ số nào

```
ATK  ← × (1 + ActualBonus)          // FULL — headline, người chơi thấy số damage nhảy vọt
HP   ← × (1 + 0.3 × ActualBonus)    // 30% để không thành "pháp sư giấy" tuyệt đối
DEF  ← × (1 + 0.3 × ActualBonus)
ActualBonus ∈ [Min(e), Max(e)]      // GDD: Max=120% tại cực cảnh tầng 36 ; điểm rơi do Cơ Duyên
```
(Chi tiết + cờ ladder-inversion ở `damage-formula.md §7` và `balance-sheet.md §3`.)

---

## 5. ⭐ BẢNG GIÁ TRỊ SUGGEST CỤ THỂ (build "chuẩn", trang bị = 0, Cơ Duyên = 0)

> Để founder nhìn **số thật**. Tất cả = `Base_LK × Γ^PL` (làm tròn). PL: R1t1=0, R8t9=7.889,
> R16t9=15.889, R24t9=23.889 → `Γ^PL` = 1.0 / 14.2 / 209.8 / 3096.

| Chỉ số | **R1 t1** (Luyện Khí Sơ Kỳ) | **R8 t9** (Đại Thừa Viên Mãn) | **R16 t9** (Thần Tôn Viên Mãn) | **R24 t9** (Vô Cực Viên Mãn) |
|---|---|---|---|---|
| HP | 850 | 12 084 | 178 333 | 2 631 815 |
| ATK | 115 | 1 635 | 24 127 | 356 069 |
| DEF | 45 | 640 | 9 441 | 139 331 |
| MP max | 120 | 1 706 | 25 176 | 371 550 |
| SPD | 110 | 162 | 239 | 353 |
| ACC / DODGE | 100 | 147 | 217 | 321 |
| Crit Rate | 18 % | 18 % | 18 % | 18 % |
| Crit DMG | ×2.20 | ×2.20 | ×2.20 | ×2.20 |
| Kháng Ngũ Hành | 0 % | 0 % | 0 % | 0 % |

**Đọc bảng:**
- HP/ATK/DEF/MP tăng mạnh (số "to" đã mắt idle): R24 ≈ **3096×** R1 — nhưng tỉ lệ giữa chúng không đổi
  → combat cân sức có nhịp y hệt ở mọi mốc (đã kiểm chứng).
- SPD/ACC/DODGE tăng **chậm** (R24 chỉ ~3.2× R1): chủ đích — turn-order/né là lớp chiến thuật, không
  được "nổ" theo magnitude.
- Crit/Kháng là **%** cố định theo cảnh giới, chỉ nhích qua trang bị → giữ combat không tự phẳng hoá.

### Ví dụ ráp số vào 1 đòn (R8 t9, skill Nuke coef 3.0, đánh địch cân sức)
- ATK 1 635 × 3.0 = **4 905** (raw) → DR 1/3 → **3 270** → ngũ hành (±10%) → crit 18% khả năng ×2.2
  → variance ±18%. Kỳ vọng ~3 270; khi crit ~7 194. HP địch ~12 084 → ~2–4 đòn mạnh + crit = hạ.
  Khớp TTK sim ~8.8 round (gồm đánh thường/sạc MP).

---

## 5.5 Hệ số tăng trưởng tầng nhỏ `c_t` & Breakthrough Bonus (founder 2026-11-29)

> Founder yêu cầu 2 khái niệm: (1) **`c_t`** = hệ số tăng trưởng RIÊNG mỗi tầng nhỏ; (2) **Breakthrough
> Bonus** = TỔNG các `c_t` của mọi tầng đã leo qua ở đại cảnh giới NGAY TRƯỚC khi đột phá. Dưới đây là
> thiết kế **tương thích hoàn toàn** với `Stat = base × 1.40^PL` (KHÔNG phải cơ chế cạnh tranh).

### Quan hệ với công thức hiện có (point quan trọng — tránh xung đột ngầm)
**`c_t` và Breakthrough Bonus là cách TÁI DIỄN GIẢI (re-parameterize) chính đường cong `Γ^PL`, KHÔNG
cộng thêm chồng lên nó** cho phần tầng chuẩn. Cụ thể, định nghĩa:

```
c_t = Γ^(t/9) − Γ^((t−1)/9)          // phần tăng của tầng t, tính theo % của base(R)
Breakthrough_Bonus(R→R+1) = Σ c_t    // t chạy qua MỌI tầng đã leo ở cảnh giới R trước khi đột phá
```

- **Tầng chuẩn t=1..9:** `Σ_{t=1}^{9} c_t = Γ − 1 = +40.0%` → **CHÍNH LÀ bước nhảy đại cảnh giới** đã
  có trong `Γ^PL` (từ base(R) lên base(R+1) = ×1.40). Nên với lối chơi chuẩn (đột phá ở tầng 9),
  Breakthrough Bonus **= bước nhảy +40% sẵn có, chỉ được viết lại dưới dạng tổng 9 mảnh `c_t`** (dễ map
  code, dễ hiểu "tích từng tầng"). **Không double-count.**
- **Tầng sâu t=10..36:** phần `Σ_{t>9} c_t` là **lớp bonus MỘT LẦN cộng thêm khi đột phá** — và nó
  chính là biên trên `Max(e)` của cơ chế Cơ Duyên trong GDD (xem §5.5-Open Question). Tức leo sâu hơn →
  tổng lớn hơn → đột phá "nổ" mạnh hơn, đúng ý founder & khớp "hậu phát tiên chí" GDD.
- **Tinh chỉnh combat (để không double power tầng sâu):** chỉ số LIÊN TỤC dùng `t_eff = min(t, 9)` trong
  `Γ^PL` — tức ngồi ở tầng sâu KHÔNG tự động mạnh lên liên tục; phần thưởng tầng sâu **chỉ hiện thực hoá
  tại thời điểm đột phá đại cảnh giới** (qua Breakthrough Bonus / ActualBonus). Điều này khớp đúng cách
  đã mô phỏng ở `balance-sheet.md` (cực cảnh mô hình hoá bằng ATK-bonus lúc đột phá, không phải PL liên tục).

### Bảng `c_t` — tầng chuẩn (t=1..9), % của base(R)
| Tầng t | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | **Σ(1..9)** |
|---|---|---|---|---|---|---|---|---|---|---|
| `c_t` | 3.81% | 3.95% | 4.11% | 4.26% | 4.42% | 4.59% | 4.77% | 4.95% | 5.14% | **40.0%** |

> **Rationale "tăng dần theo t":** `c_t` tăng nhẹ từ +3.81% (t1) → +5.14% (t9) — tầng sau "đáng" hơn tầng
> trước (cảm giác càng gần viên mãn càng bứt tốc), và tổng telescoping đúng = +40% (bước đại cảnh giới).

### Bảng tầng sâu (t=10..36) — tổng tích luỹ = biên trên Cơ Duyên `Max(e)`
`e = t − 9`; `Σ_{10}^{t} c_t = Max(e) = 120% × (e/27)^0.8` (đúng đường cong GDD).

| Tầng t | 10 | 15 | 20 | 24 | 30 | 36 (cực cảnh) |
|---|---|---|---|---|---|---|
| `e` | 1 | 6 | 11 | 15 | 21 | 27 |
| **Σ c_t tầng sâu (= Max(e))** | 8.6% | 36.0% | 58.5% | 75.0% | 98.1% | **120.0%** |
| `c_t` biên (marginal) | 8.6% | 4.9% | 4.3% | 4.0% | 3.8% | 3.6% |

> Tầng sâu: marginal `c_t` **giảm dần** (đường cong GDD `(e/27)^0.8` lồi xuống) — mỗi tầng sâu thêm vẫn
> tăng TỔNG nhưng biên giảm (đúng thiết kế diminishing của GDD; tổng vẫn luôn tốt hơn → tích sâu "bõ công").

### Ví dụ số (đột phá R1 tầng 9 → R2) — ATK base R1 = 115
| Mốc | ATK | Ghi chú |
|---|---|---|
| R1 t1 | 115.0 | đầu cảnh giới |
| R1 t9 (Viên Mãn) | 155.1 | đã tích `Σ c_t(1..8)` = +34.9% |
| **R2 t1 (sau đột phá chuẩn)** | **161.0** | Breakthrough Bonus `Σ c_t(1..9) = +40%` → +46 so với R1 t1 |
| R2 t1 (nếu nén tới **tầng 20** rồi đột phá, Cơ Duyên roll trung bình ~0.5) | **~227** | thêm deep Σc_t: ActualBonus ≈ +41% (trong [23.4%, 58.5%]) đổ vào ATK |

→ Đột phá chuẩn: ATK 115→161 (phần +40% = tổng 9 mảnh `c_t`). Nén tầng sâu (vd t20): cộng thêm lớp
ActualBonus (headline vào ATK, HP/DEF ×0.3 — §4) → ATK bùng lên ~227. Càng sâu, `Σ c_t` tầng sâu càng
lớn → cú đột phá càng mạnh.

### ⚠️ OPEN QUESTION cho `cultivation-progression-designer`
Tôi đã **ĐỊNH NGHĨA `c_t` tầng sâu sao cho `Σ_{10}^{9+e} c_t = Max(e) = 120%×(e/27)^0.8`** — tức khái
niệm "Breakthrough Bonus tầng sâu" của founder và cơ chế **Cơ Duyên `Potential_range`/`ActualBonus`** đã
chốt trong GDD trở thành **MỘT cơ chế duy nhất** (không phải hai bonus tách rời gây double-count). Tôi
**KHÔNG tự sửa** ý nghĩa `Max(e)`/`ActualBonus` trong GDD — chỉ biểu diễn nó dưới dạng tổng `c_t`.
**Cần progression xác nhận** phép đồng nhất này (c_t tầng sâu ↔ Max(e)). Nếu progression muốn
"Breakthrough Bonus tầng sâu" là lớp RIÊNG, TÁCH khỏi Cơ Duyên → sẽ double-count, cần bàn lại trước khi
lock. (Phần tầng chuẩn Σ(1..9)=+40% = bước `Γ` sẵn có, không đụng chạm gì.)

---

## 6. Ngoài phạm vi
- Giá trị & nguồn **trang bị/pháp bảo** (cột `Σ Trang_bị`), tài nguyên Cơ Duyên → `game-economy-designer`.
- Tên chính thức chỉ số/công pháp → `xianxia-narrative-writer` (tôi dùng tên Hán-Việt tạm).
- Hồ sơ stat path khác (Luyện Thể HP/DEF cao…) → thiết kế khi path đó build (Roadmap).
- **Câu hỏi ladder-inversion** chờ founder quyết sau khi xem bảng này — dữ liệu mới (high-variance:
  inversion 86.8% → **74.6%**) ở `balance-sheet.md §3.1`.
