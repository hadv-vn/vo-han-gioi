# Combat — Balance Sheet & Kết quả Mô phỏng (Path LUYỆN KHÍ)

> Chủ sở hữu: `combat-designer`. Tổng hợp hệ số + kết quả kiểm chứng TTK/win-rate.
> Script mô phỏng: `docs/combat/sim/ttk_sim.py` (Monte Carlo, 3000 trận/kịch bản, seed cố định).
> **⚠️ MỌI SỐ ILLUSTRATIVE — cần playtest trước khi lock.** Đúng tinh thần GDD.

---

## 1. Bảng hệ số combat (illustrative) — nguồn cho mọi tài liệu

| Hệ số | Giá trị | Vai trò |
|---|---|---|
| `HP0 / ATK0 / DEF0 / SPD0 / MP0` | 1000 / 100 / 50 / 100 / 100 | base R1 t1 (trung tính) |
| `Γ` (primary scale/đại cảnh giới) | **1.40** | HP, ATK, DEF, MP |
| `Γ_spd`, `Γ_acc` | 1.05 | SPD, ACC/DODGE (scale chậm) |
| `C_K` (mẫu DR) | 2.0 | DR cân sức = 1/3 |
| Crit base / Crit DMG | **18 % / ×2.2** | HIGH-VARIANCE (founder 2026-11-29) |
| Variance | **±18 %** | high-variance (kịch tính, cho upset) |
| Hit floor / ceil | 55 % / 99 % | chống miss/hit tuyệt đối |
| Ngũ hành khắc | +10 % / −10 % | dưới trần ±25 % |
| Cơ Duyên → ATK / HP / DEF | ×1.0 / ×0.3 / ×0.3 của ActualBonus | CB-7 |
| `τ` (knob độ khó) | 0.80–1.25 | tinh chỉnh encounter |

PL liên tục: `PL(R,t) = (R−1) + (t−1)/9`; `Stat = base × Γ^PL`.

---

## 2. KẾT QUẢ MÔ PHỎNG (3000 trận/dòng) — HIGH-VARIANCE (crit 18%/×2.2, var ±18%)

### Scenario 1 — Matched duel (cân sức, tầng 1) ở 4 mốc: **xác nhận scale-invariance**
| Trận | Win A | TTK (round) |
|---|---|---|
| R1 vs R1 | 50.6 % | 8.7 ±2.8 |
| R8 vs R8 | 50.0 % | 8.8 ±2.9 |
| R16 vs R16 | 49.8 % | 8.8 ±2.8 |
| R24 vs R24 | 49.1 % | 8.8 ±2.8 |

→ **TTK ≈ 8.8 round GIỐNG HỆT ở R1→R24.** Công thức KHÔNG phẳng hoá, KHÔNG nổ tung theo cảnh giới.
(TTK ngắn hơn bản low-variance ~12.4 vì crit kết liễu nhanh hơn — nhịp gọn, hợp mobile.)

### Scenario 1b — Knob `τ` (cùng cảnh giới R8): **band win-rate 60–75% (câu a founder hỏi)**
| τ địch | Win người chơi | TTK |
|---|---|---|
| 0.80 | 93.5 % | 7.4 |
| **0.90** | **76.0 %** | 8.3 |
| **~0.92 (nội suy)** | **~65–70 %** | ~8.5 |
| 1.00 | 49.5 % | 8.7 |
| 1.10 | 25.2 % | 8.5 |
| 1.20 | 11.2 % | 7.7 |
| 1.30 | 3.4 % | 6.9 |

→ **Band 60–75% giờ rơi vào `τ ≈ 0.90–0.94`** (rộng & bớt nhạy hơn mức low-variance cũ ~0.95). Knob `τ`
mượt hơn nhờ variance cao → dễ tuning hơn.

### Scenario 2 — Chênh sức mạnh + **% LỘI NGƯỢC DÒNG (câu b founder hỏi)**
| Chênh (A mạnh hơn) | Win A | **UPSET (bên yếu thắng)** | TTK |
|---|---|---|---|
| +1 tầng nhỏ | 68.8 % | **31.2 %** | 8.7 |
| +4 tầng (~0.44 đcg) | 94.9 % | 5.1 % | 7.5 |
| +5 tầng (~0.56 đcg) | 97.2 % | 2.8 % | 7.0 |
| **+1 đại cảnh giới** | 100 % | **0.0 %** | 5.4 |
| +2 đại cảnh giới | 100 % | 0.0 % | 3.3 |

→ **Kịch tính đủ đô ở trận GẦN CÂN SỨC:** +1 tầng → bên yếu lật kèo **31.2%** (gần 1/3 trận!). Nhưng
**chênh LỚN vẫn áp chế:** +1 đại cảnh giới = 0% upset → hierarchy xianxia GIỮ NGUYÊN (variance không đủ
lật `Γ=1.40`). Đây là kết quả mong muốn: **drama sống ở trận sát sao, không phá cấu trúc cảnh giới.**

> **Trả lời trực tiếp founder:** "band 60–75% ở chênh 1 cảnh giới" — chênh 1 **đại cảnh giới** vẫn 100%
> (áp chế, không lật được); band 60–75% & upset kịch tính nằm ở chênh **sub-realm** (+1 tầng → 68.8%,
> upset 31%) và ở `τ≈0.92`. Nếu founder muốn upset XẢY RA CẢ Ở chênh 1 đại cảnh giới, phải **hạ `Γ`**
> (phá bớt áp chế xianxia) — đây là quyết định đụng đường cong sức mạnh, cần bàn với progression (§5).

### Scenario 3 — Ngũ hành ±10% (mirror R8)
| Trận | Win A | TTK |
|---|---|---|
| Kim (khắc) vs Mộc (bị khắc) | **76.5 %** | 8.5 |

→ High-variance tự mềm hoá ngũ hành: mirror-counter 91% (cũ) → **76.5%** (mới) — "lớp chiến thuật mạnh,
không auto-win". Giữ ±10% (dưới trần ±25%).

### Scenario 4 — Cơ Duyên (CB-7): **biên độ "cảm nhận được" nhưng không phá balance**
| Trận | Win A | TTK |
|---|---|---|
| Cực cảnh Nghịch Duyên (min 48%) vs tầng-9 (0%), cùng R8 | 96.4 % | 6.0 |
| Cực cảnh trung bình (~84%) vs tầng-9 | 99.8 % | 4.6 |
| Cực cảnh Kỳ Ngộ (max 120%) vs tầng-9 | 99.9 % | 3.6 |
| Kỳ Ngộ(120%) vs Nghịch(48%) — 2 người cùng cực cảnh | 96.0 % | 4.8 |

→ **Cảm nhận rõ:** TTK vs hình nộm cân sức 6.0 (min) → 3.6 (max) = **~1.7× tốc độ giết**. **Sàn vẫn mạnh:**
Nghịch Duyên (48%) thắng người không nén tầng sâu 96.4% → "tích sâu luôn bõ công". High-variance cho
người kém may (Nghịch) ~4% cửa lật khi đấu người Kỳ Ngộ cùng cực cảnh (thêm chút kịch tính). Đáp ứng SIM-6.

---

## 3. ⚠️ OUTLIER / CỜ ĐỎ phát hiện (cần xác nhận)

### 3.1 Ladder-inversion do Cơ Duyên cực cảnh — **CHỜ FOUNDER QUYẾT** (sau khi xem character-stats.md)
| Trận | Win (low-var cũ) | **Win (high-var MỚI)** |
|---|---|---|
| Cực cảnh R5 Kỳ Ngộ (120%) vs R6 tầng-9 thường | 86.8 % | **74.6 %** |
| Cực cảnh R5 Nghịch Duyên (48%) vs R6 tầng-9 thường | 1.3 % | **9.0 %** |

- `Max=120% → ATK×2.20 > Γ=1.40` (1 bước đại cảnh giới). Roll Cơ Duyên cao vẫn **đảo ngược ~1 đại cảnh
  giới về MẶT CÔNG**, nhưng high-variance đã **giảm độ áp đảo 86.8% → 74.6%** (R6 phản kèo được ~25%).
- Founder (2026-11-29) muốn **xem `character-stats.md` trước rồi mới quyết** → đây là **dữ liệu mới** để
  tham khảo, chưa cần quyết lại ngay. **KHÔNG tự sửa** (đụng đường cong sức mạnh của progression).
- **Nếu sau này muốn inversion < 1 đại cảnh giới:** (a) combat chia bonus mềm hơn ATK 65%/HP+DEF 35%
  (tôi đổi được, 1 dòng); hoặc (b) progression hạ `Bonus_max` 120%→~85%.

### 3.2 Matched TTK ~8.8 round
- Trận cân sức ~8.8 round (gọn, hợp mobile). Trận người chơi ưu thế (τ<1) ngắn hơn. Không còn lo "dài".
  Đổi lại độ lệch chuẩn cao hơn (±2.8) do crit — đúng tinh thần kịch tính founder chọn.

---

## 4. Rủi ro & cách kiểm chứng (bắt buộc theo quy trình)

| Thay đổi balance | Ảnh hưởng TTK/độ khó | Cách kiểm chứng |
|---|---|---|
| Đổi `Γ` (vd 1.40→1.30) | hierarchy cảnh giới dốc hơn/thoải hơn; inversion Cơ Duyên đổi theo | chạy lại `ttk_sim.py` Scenario 2 + 4 |
| Đổi `τ` ải | win-rate người chơi (knob nhạy ±0.05) | Scenario 1b |
| **Crit/variance (ĐÃ TĂNG)** 18%/×2.2/±18% | upset ~31% ở +1 tầng; chênh LỚN vẫn áp chế (0% ở +1 đcg) | đã re-sim (§2), founder đã chốt khẩu vị |
| Đẩy Crit DMG >×3 | bắt đầu phẳng hoá cả chênh ~nửa đại cảnh giới | giữ trần mềm ×3.0 |
| Tăng ngũ hành >±10% | mirror-counter tiến tới auto-win (hệ áp đảo) | Scenario 3 (giờ 76.5%) |
| PvP (tương lai) | mirror-counter 76.5% + variance Cơ Duyên: cân nhắc lại khẩu vị | nhánh combat riêng nếu cần — chưa làm |

---

## 5. NGOÀI PHẠM VI (đã đọc, xác nhận xử lý sau)

### Progression / Game Designer
- **Ladder-inversion Cơ Duyên (§3.1):** `Bonus_max=120%` của GDD khiến roll cao vượt 1 bước cảnh giới
  về công. Cần xác nhận hoặc phối hợp hạ `Bonus_max`. **KHÔNG tự sửa** (thuộc đường cong sức mạnh của
  progression).
- Đường cong exp/rate/Giới-boost, số cảnh giới/Giới: nhận làm input, không tự quyết.

### Economy
- Giá trị thưởng thí luyện/first-clear (ECON-3), giá linh lực/vật phẩm hồi MP, định nghĩa tài nguyên
  **Cơ Duyên** (ECON-6: random thuần hay farm được — ảnh hưởng phân phối `CoDuyen_roll`, tôi chỉ map
  range→stat). **Không định giá.**

### CB-6 (Dị Nhân) & CB-8 (tổ hợp multi-path) — PLACEHOLDER (chưa thiết kế round này)
> Đã đọc CB-6/CB-8 trong GDD. Theo Roadmap (khoá Luyện Khí trước), **chưa thiết kế chi tiết**. Khi build:
> - **CB-6 (Dị Nhân):** cần cơ chế combat đặc thù/mốc (passive/biến dị), không theo khuôn 3 path kia.
> - **CB-8 (multi-path):** cần quyết cách cộng gộp stat nhiều path (cộng thẳng / trọng số / synergy /
>   diminishing khi dàn đều) + liên quan đề xuất giới hạn tốc độ idle multi-path (cần founder xác nhận
>   khẩu vị). Sẽ re-sim khi có ≥2 path. Ghi nhận để không bỏ sót.
