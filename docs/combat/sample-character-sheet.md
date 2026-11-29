# Combat — Sample Character Sheet (Nhân vật mẫu đầy đủ, snapshot 1 điểm)

> Chủ sở hữu: `combat-designer`. **File này ≠ `character-stats.md`.**
> - `character-stats.md` = bảng **scaling tổng quát** qua nhiều mốc (R1→R24) + công thức.
> - **File này = SNAPSHOT ĐẦY ĐỦ của MỘT nhân vật tại MỘT điểm cụ thể** — "một nhân vật thật trông như
>   thế nào", dùng làm **template tham chiếu khi lập trình** (map thẳng sang data class/struct).
>
> **⚠️ MỌI SỐ ILLUSTRATIVE — cần playtest.** Hệ số nền: `damage-formula.md`, `skills.md`, `character-stats.md`.

---

## Điểm chụp (snapshot point)

| Thuộc tính | Giá trị |
|---|---|
| Tên (placeholder — lore đặt sau) | **"Nhân vật mẫu — Luyện Khí R1t1"** |
| Path | Luyện Khí |
| Đại cảnh giới `R` | 1 (Luyện Khí) |
| Tầng `t` | 1 (Sơ Kỳ) |
| **PL** = (R−1)+(t−1)/9 | **0.000** → `Γ^PL = 1.40^0 = 1.0` |
| Trang bị | **KHÔNG** (Σ Trang_bị = 0) |
| Cơ Duyên | **chưa roll / mặc định** (ActualBonus = 0) |
| Linh căn (hệ ngũ hành bẩm sinh) | *placeholder* = **Kim** (lore/economy quyết sau; skill "chọn hệ" kế thừa) |

> Vì PL=0, trang bị=0, Cơ Duyên=0 → mọi stat = **base Luyện Khí thuần** (dễ kiểm tra tay nhất). Đây là
> trạng thái **nhân vật mới bắt đầu game**.

---

## 1. PRIMARY STATS (scale theo cảnh giới: `Stat = Base_trungtính × Flavor_LK × 1.40^PL`)

| Field | **Giá trị (R1t1)** | Công thức/Nguồn | Vai trò trong combat |
|---|---|---|---|
| `hp_max` (Sinh Lực) | **850** | 1000 × 0.85 × 1.40^0 | Máu tối đa; về 0 = tử trận |
| `atk` (Linh Công) | **115** | 100 × 1.15 × 1.40^0 | Sát thương kỹ năng — stat chủ lực Luyện Khí |
| `def` (Linh Kháng) | **45** | 50 × 0.90 × 1.40^0 | Vào DR giảm sát thương (xem §5) |
| `mp_max` (Linh Lực) | **120** | 100 × 1.20 × 1.40^0 | Tài nguyên dùng skill |
| `spd` (Thân Pháp) | **110** | 100 × 1.10 × 1.05^0 | Quyết định thứ tự lượt (cao đi trước) |
| `acc` (Chính Xác) | **100** | 100 × 1.00 × 1.05^0 | Vào công thức tỉ lệ trúng (§5) |
| `dodge` (Né Tránh) | **100** | 100 × 1.00 × 1.05^0 | Giảm tỉ lệ bị trúng của địch |

---

## 2. SECONDARY STATS — dạng % (KHÔNG scale theo cảnh giới; chỉ tăng qua trang bị)

| Field | **Giá trị (R1t1)** | Công thức/Nguồn | Vai trò |
|---|---|---|---|
| `crit_rate` (Chí Mạng) | **0.18** (18 %) | base high-variance (founder 2026-11-29) | Xác suất đòn chí mạng; cap 100 % |
| `crit_dmg` (Bạo Thương) | **2.20** (×2.2) | base high-variance | Hệ số nhân khi crit; trần mềm ×3.0 |

---

## 3. RESISTANCE — Kháng Ngũ Hành (5 field, mặc định 0; chỉ tăng qua trang bị)

| Field | **Giá trị (R1t1)** | Nguồn | Vai trò |
|---|---|---|---|
| `res_kim` | **0 %** | trang bị (chưa có) | Giảm % sát thương đòn hệ Kim nhận vào |
| `res_moc` | **0 %** | — | …hệ Mộc |
| `res_thuy` | **0 %** | — | …hệ Thuỷ |
| `res_hoa` | **0 %** | — | …hệ Hoả |
| `res_tho` | **0 %** | — | …hệ Thổ |

> Trần kháng mỗi hệ = 50 % (chống "miễn thương"). Áp sau ElemMult trong công thức sát thương (§5).

---

## 4. RESOURCE RUNTIME & REGEN (trạng thái lúc vào trận)

| Field | **Giá trị (R1t1)** | Công thức/Nguồn | Vai trò |
|---|---|---|---|
| `hp_current` | **850** | = `hp_max` khi đầy | Máu hiện tại |
| `mp_current` (đầu trận) | **60** | 50 % × `mp_max` | MP khởi đầu — không mở trận bằng chiêu lớn |
| `shield` | **0** | từ skill S3 (chưa mở ở R1) | Giáp tạm hấp thụ sát thương trước HP |
| `mp_regen_per_turn` | **+14.4** | 12 % × `mp_max` | Hồi MP mỗi lượt |
| `mp_regen_on_basic` | **+9.6** | 8 % × `mp_max` | Hồi thêm khi dùng đánh thường |

---

## 5. HẰNG SỐ CÔNG THỨC ÁP LÊN NHÂN VẬT (global — cần cho tính sát thương)

> Không phải field riêng nhân vật nhưng **bắt buộc có khi code combat**. Trích từ `damage-formula.md`.

| Hằng số | Giá trị | Dùng ở |
|---|---|---|
| `C_K` (mẫu DR) | 2.0 | `DR = def_def / (def_def + C_K × DEF_ref(PL_att))`; R1t1 cân sức → DR = 1/3 |
| `variance` | Uniform(0.82, 1.18) | nhân cuối mỗi đòn (±18 %) |
| `hit = clamp(0.90 + 0.5×(acc−dodge)/(acc+dodge), 0.55, 0.99)` | cân sức → **0.90** | tỉ lệ trúng |
| `elem_mult` khắc / bị khắc / trung tính | 1.10 / 0.90 / 1.00 | ngũ hành |
| Công thức sát thương | `atk × coef × (1−DR) × elem × crit × variance` | — |

---

## 6. MODIFIERS (hiện = 0 ở snapshot này — chỗ trống cho hệ thống tương lai)

| Field | **Giá trị (R1t1)** | Ghi chú |
|---|---|---|
| `equip_mult` (Σ trang bị) | **0** | economy/itemization định nghĩa sau |
| `coduyen_atk_bonus` (ActualBonus) | **0** | CB-7: ATK × (1 + bonus); chưa roll |
| `coduyen_hp_bonus` | **0** | = 0.3 × ActualBonus |
| `coduyen_def_bonus` | **0** | = 0.3 × ActualBonus |
| buffs/debuffs đang chịu | **[]** (rỗng) | runtime: giảm SPD/câm skill/ATK-up… |

---

## 7. SKILL LOADOUT (mở theo cảnh giới — tại R1 chỉ có 2 skill)

| Slot | Tên (placeholder) | Mở tại | Loại | Coef | MP cost | CD | Hệ | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| Đánh thường | Linh Khí Trảm | R1 | Đơn | 1.2 | **−9.6** (HỒI) | 0 | Kim (linh căn) | sạc MP |
| S1 | Ngũ Hành Phù | R1 | Đơn, nuke | 3.0 | **42** (35 %) | 2 lượt | chọn hệ | sát thương dồn |
| S2 / S3 / S4 / Ultimate | — | R2 / R4 / R5 / R3 | — | — | — | — | — | **CHƯA mở ở R1t1** |

**Ví dụ sát thương thực tế (S1 Ngũ Hành Phù hệ Kim, đánh hình nộm cân sức R1t1 DEF 45, trung tính hệ):**
- Raw = 115 × 3.0 = 345 → DR 1/3 → 230 → elem ×1.0 → kỳ vọng crit 230×(1+0.18×1.2)=**~280** (variance ±18 %).
- HP hình nộm 850 → cần ~3 phát S1 (hoặc ít hơn nếu crit) + đánh thường sạc MP.

---

## 8. BIỂU DIỄN DỮ LIỆU (gợi ý map sang code — illustrative)

```jsonc
// SampleCharacter — Luyện Khí R1t1, no gear, CoDuyen=0
{
  "id": "sample_lk_r1t1",
  "path": "luyen_khi",
  "realm": 1, "tier": 1, "pl": 0.0,
  "element": "kim",                 // linh căn (placeholder)

  "primary": {                      // scale = base * 1.40^pl  (spd/acc/dodge: *1.05^pl)
    "hp_max": 850, "atk": 115, "def": 45, "mp_max": 120,
    "spd": 110, "acc": 100, "dodge": 100
  },
  "secondary": { "crit_rate": 0.18, "crit_dmg": 2.20 },   // flat %, không scale pl
  "resist": { "kim": 0, "moc": 0, "thuy": 0, "hoa": 0, "tho": 0 },  // cap 0.50

  "runtime": { "hp": 850, "mp": 60, "shield": 0,
               "mp_regen_turn": 14.4, "mp_regen_basic": 9.6,
               "buffs": [] },

  "modifiers": { "equip_mult": 0.0,
                 "coduyen_atk": 0.0, "coduyen_hp": 0.0, "coduyen_def": 0.0 },

  "skills": [
    { "slot": "basic", "coef": 1.2, "mp": -9.6, "cd": 0 },
    { "slot": "s1",    "coef": 3.0, "mp": 42,   "cd": 2, "element": "kim" }
    // s2/s3/s4/ult: locked at R1
  ]
}
```

```python
# Hằng số combat global (không thuộc struct nhân vật)
C_K = 2.0
VARIANCE = (0.82, 1.18)
HIT_FLOOR, HIT_CEIL = 0.55, 0.99
ELEM = {"adv": 1.10, "dis": 0.90, "neu": 1.00}
GAMMA = 1.40; GAMMA_SPD = GAMMA_ACC = 1.05
```

---

## 8.5 Hệ số tăng trưởng tầng nhỏ `c_t` & Breakthrough Bonus (trạng thái của nhân vật mẫu)

> Khái niệm founder thêm 2026-11-29. Định nghĩa đầy đủ + bảng + Open Question: `character-stats.md §5.5`.

| Field | **Giá trị (R1t1)** | Công thức/Nguồn | Vai trò |
|---|---|---|---|
| `tier_growth_accum` (Σ c_t đã tích ở R1) | **0.0 %** | nhân vật đang ở t1, chưa leo tầng nào | Tổng `c_t` tích luỹ trong cảnh giới hiện tại |
| `c_t_next` (hệ số tầng kế, t1→t2) | **+3.81 %** | `c_1 = Γ^(1/9) − Γ^0` | Phần ATK/HP/DEF sẽ tăng khi lên t2 |
| `breakthrough_bonus_if_now` | **n/a** | chưa tới t9, chưa đủ điều kiện đột phá | Khi đột phá R1→R2: `Σ c_t(1..D)` |

**Nhân vật mẫu đang ở R1 tầng 1 → chưa tích tầng nào → `tier_growth_accum = 0`.** Khi leo dần:
- Lên tầng 2: ATK 115 → 115×(1+c_1) = 115×1.0381 = **119.4** (`tier_growth_accum` = 3.81%).
- Tới tầng 9 (Viên Mãn): ATK ≈ **155.1** (`tier_growth_accum` = 34.9% = Σ c_t(1..8)).
- Đột phá R1→R2 (chuẩn, tầng 9): Breakthrough Bonus = `Σ c_t(1..9)` = **+40%** → ATK R2 t1 = **161.0**.
  (Phần +40% này = đúng bước `Γ` đã có trong `Stat = base × 1.40^PL`, không cộng chồng — xem §5.5.)

```jsonc
// bổ sung vào struct (mục 8) — trạng thái tăng trưởng tầng nhỏ
"tier_growth": {
  "accum": 0.0,              // Σ c_t đã tích ở cảnh giới hiện tại (R1); R1t1 => 0
  "c_next": 0.0381,          // c_t của tầng kế (t1->t2)
  "deep_tier": false         // chưa vào tầng sâu (t>9)
}
```

---

## 9. Lưu ý
- **Đây là SNAPSHOT tại R1t1, không trang bị, Cơ Duyên=0.** KHÔNG thay thế `character-stats.md` (scaling
  tổng quát). Để xem nhân vật ở R8t9/R16t9/R24t9, nhân primary với `1.40^PL` tương ứng (bảng
  `character-stats.md §5`).
- Tên field tạm (Hán-Việt/English) để code map — **tên hiển thị chính thức** thuộc `xianxia-narrative-writer`.
- Nguồn & độ lớn **trang bị/pháp bảo, tài nguyên Cơ Duyên** → `game-economy-designer`.
