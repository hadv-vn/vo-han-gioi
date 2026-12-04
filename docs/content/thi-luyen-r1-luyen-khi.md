# Thí Luyện R1 — Luyện Khí: "Thanh Vụ Lâm" (nội dung mẫu đầu tiên)

Chủ sở hữu: `combat-designer`. Neo vào `full-stat-progression-table.md`, `enemy-ai.md`,
`balance-sheet.md`, `docs/progression/core-loop-and-realms.md`.

> ⚠️ **NỘI DUNG MẪU ĐƠN GIẢN** — đây là khu Thí Luyện ĐẦU TIÊN cho path Luyện Khí, cảnh giới
> R1 (Tu Chân Giới). Chỉ 4 trận, 3 loại quái + 1 boss. Founder **tự mở rộng thêm trận/khu vực/
> cảnh giới sau** (KHÔNG làm đầy đủ 28 cảnh giới ở lượt này).
> **MỌI SỐ ILLUSTRATIVE — cần playtest.** Không chạy sim mới: dùng công thức đã CHỐT
> (`damage-formula.md`) + band win-rate đã có trong `balance-sheet.md` (scale-invariant → áp cho R1).

---

## Input đã CHỐT dùng ở đây (không tính lại)

| Nguồn | Giá trị dùng |
|---|---|
| `full-stat-progression-table.md` (R1 Luyện Khí) | **Baseline người chơi R1 t1: HP 850 / ATK 115 / DEF 45 / MP 120 / SPD 110.** Tầng cao hơn xem bảng gốc. |
| `damage-formula.md` | `SátThương = ATK×Coef×(1−DR)×ElemMult×CritMult×Variance`; DR cân sức = 1/3; Crit 18%/×2.2; Var ±18%; Hit cân sức 90%; ngũ hành khắc ±10%. |
| `damage-formula.md §5` | Stat địch = `Stat_người_chơi × τ` (τ nhân HP & ATK ở **cùng cảnh giới** người chơi — KHÔNG bắt đánh địch cao cảnh giới hơn). |
| `skills.md` (gate R1) | Người chơi ở R1 **chỉ có Đánh thường (coef 1.2, hồi 8% MP) + S1 Ngũ Hành Phù (coef 3.0, 35% MP, CD 2, chọn hệ)**. CHƯA có AoE/shield/ultimate. |
| `enemy-ai.md` | Khung AI: quái thường = cây quyết định đơn giản; tinh anh = +1 cơ chế; boss = nhiều pha + telegraph. |
| `core-loop-and-realms.md` §"Vào Thí luyện/Combat" | Cổng mở theo cảnh giới (Thí Luyện Tu Chân mở ở R1); người chơi chủ động chọn trận; thắng → thưởng progression + first-time-clear. |

### Giả định (cần xác nhận)
- **Tham chiếu stat tính theo mốc R1 t1** (lúc cổng mở). Vì địch scale theo PL người chơi (`×τ`),
  độ khó TƯƠNG ĐỐI giữ nguyên dù người chơi vào ở t1 hay t9 → số dưới là minh hoạ tại t1.
- **Combat đơn-nhân-vật** (1 người chơi vs 1–2 địch/trận) theo `skills.md` (5 slot/1 nhân vật).
  Vì R1 **chưa có AoE**, mọi trận giữ **tối đa 2 địch** để không bắt người chơi gồng thiếu công cụ.
- **Tên địa điểm/quái/boss dưới đây là nhãn tạm** — `lore/01-realms-lore.md` mới chỉ có tên cảnh
  giới, chưa có tên địa danh. Tên chính thức + flavor thuộc `xianxia-narrative-writer`.

---

## 1. Bối cảnh (tóm tắt)

**Thanh Vụ Lâm** — rừng sương xanh ở ngoại vực Tu Chân Giới, nơi tán tu nhập môn đến "khai đao"
đầu tiên. Linh khí loãng, yêu thú tầng thấp và vài tán tu lạc đạo lảng vảng. Khớp mạch lore Khối I
("Từ phàm thai nhập đạo") và phân loại địch Tu Chân Giới = *yêu thú/tán tu thấp* (`enemy-ai.md`).
Đây là nơi dạy core loop combat: **đánh thường để sạc MP → dồn S1 kết liễu**.

---

## 2. Danh sách quái thường (2–3 loại)

> **Cách đặt số:** mỗi quái có một *ngân sách threat ≈ τ* (theo `enemy-ai.md`: quái thường τ 0.80–0.96),
> nhưng **phân bổ lại** HP/ATK/DEF/SPD theo vai trò → cùng ngân sách, khác lối chơi (thiết kế "taste":
> trường hợp đặc biệt biến mất, chỉ đổi phân bổ). τ nhân vào HP & ATK (theo `damage-formula §5`);
> DEF/SPD là lựa chọn phân bổ, ghi rõ hệ số so với baseline người chơi R1 t1.

| Quái | Hệ | Vai trò | HP | ATK | DEF | SPD | AI (enemy-ai.md) | τ hiệu dụng |
|---|---|---|---|---|---|---|---|---|
| **Thiết Giáp Linh Quy** | Thổ | Cận chiến "máu trâu" — bao cát, đánh chậm | 935 (×1.10) | 63 (×0.55) | 72 (×1.60) | 90 | Quái thường, **chỉ đánh thường**, TARGET "ngây" | ~0.80 (HP cao bù ATK thấp) |
| **Thanh Vũ Linh Điểu** | Mộc | Tầm xa sát thương cao — "glass cannon", ra đòn trước | 468 (×0.55) | 132 (×1.15) | 32 (×0.70) | 125 | Quái thường, **có nuke** "Thanh Vũ Trảm" (coef 2.2, Mộc) khi đủ MP; TARGET "hung hãn" (HP% thấp nhất) | ~0.88 (nguy nếu bỏ mặc) |
| **Tán Tu Kiếm Khách** | Kim | Cân bằng — lính thủ, dùng ở trận tinh anh | 808 (×0.95) | 109 (×0.95) | 43 (×0.95) | 112 | Thường: đánh thường + nuke nhẹ. **Bản tinh anh (τ 1.05)** thêm **1 cơ chế Cuồng Bạo**: HP<40% → +25% ATK | 0.90 (thường) / 1.05 (tinh anh) |

**Rationale phân bổ (định lượng):**
- Linh Quy ATK 63, coef nuke không có → sát thương/lượt lên người chơi ≈ `63×1.2×(1−0.333) ≈ 50`
  (DR người chơi 1/3). Ít đau → vai trò "dạy kiên nhẫn dồn S1", không gây áp lực. Nhưng HP 935 >
  HP người chơi → **không hạ nhanh bằng đánh thường**, buộc dùng S1 (đúng mục tiêu dạy skill).
- Linh Điểu ATK 132 > ATK người chơi, lại đi trước (SPD 125 > 110) → **nếu không ưu tiên hạ, nó
  burst đau**: nuke coef 2.2 ≈ `132×2.2×0.667 ≈ 194`/phát. Dạy bài học **tập trung hạ DPS trước**.
  HP 468 thấp → S1 (coef 3.0) hạ gọn trong ~2 đòn.
- Kiếm Khách để dành cho trận tinh anh (thử thách tuỳ chọn), cơ chế Cuồng Bạo trừng phạt "rề rà".

---

## 3. Boss khu vực — **Hắc Phong Lang Vương** (Mộc, 2 pha)

> Đây là **boss KHU VỰC** (capstone của 1 khu mẫu), KHÔNG phải "Boss Giới" cao trào. Vì vậy τ đặt
> **thấp hơn band Boss Giới** (`balance-sheet` ghi Boss Giới τ 1.20–1.30, win 3–11% — quá gắt cho
> boss ĐẦU TIÊN người chơi gặp). Chọn **τ_ATK 1.10 + đệm HP ×1.35** cho pacing 2 pha → win-rate ~25–30%
> (gần band tinh anh), "khó mà làm được" đúng tinh thần first-clear.

| Thông số | Giá trị | Ghi chú |
|---|---|---|
| HP | **1,610** | = 850 × 1.10 × 1.35 (đệm HP cho đủ 2 pha; ×1.35 là lựa chọn pacing — illustrative) |
| ATK | **127** | = 115 × 1.10 (τ_ATK 1.10) |
| DEF | **54** | = 45 × 1.20 |
| SPD | 108 | hơi chậm hơn người chơi |
| Hệ | **Mộc** | Người chơi mang S1 hệ **Kim** → Kim khắc Mộc **+10% dmg** (thưởng chuẩn bị hệ, `enemy-ai §Ngũ hành boss`). KHÔNG khắc toàn kit (chỉ 1 hệ) → không "phải đúng hệ mới thắng". |

### Pattern 2 pha (telegraph rõ — chống cảm giác bất công)

| Pha | Ngưỡng HP | Hành vi |
|---|---|---|
| **Pha 1** | 100–50% | Luân phiên đánh thường; **mỗi 3 lượt** tung **Phong Nhận Trảm** (nuke đơn, coef 2.2, Mộc) — *telegraph 1 lượt trước* ("đang tụ phong nhận"). |
| **Pha 2 (cuồng)** | < 50% | **Vào pha: tự buff +25% ATK 1 lần** (telegraph). Sau đó **mỗi 2 lượt** 1 Phong Nhận Trảm (coef 2.2). Đua DPS — người chơi phải kết liễu trước khi bị bào mòn. |

### Cây quyết định boss (rút gọn từ `enemy-ai.md §3`)
```
MỖI LƯỢT:
  1. NẾU vừa vào Pha 2 VÀ chưa buff → tự buff +25% ATK (telegraph 1 lượt).
  2. NẾU Phong Nhận Trảm sẵn sàng (CD theo pha) → telegraph rồi tung lượt kế.
  3. NGƯỢC LẠI → đánh thường.
```
- Chỉ 2 pha, 1 skill nguy hiểm + 1 self-buff → **đơn giản đúng yêu cầu "không cần nhiều phase"**,
  nhưng vẫn có cao trào (burst pha 2) + cửa sổ phản ứng (telegraph).
- **Anti-softlock:** nếu người chơi thiếu burst, boss không hồi máu → trận luôn hội tụ.

---

## 4. Thứ tự trận đấu (4 trận, khó dần)

| # | Trận | Đội hình | τ hiệu dụng | Mục đích dạy | Win-rate dự kiến* |
|---|---|---|---|---|---|
| 1 | Nhập Lâm | 1× Thiết Giáp Linh Quy | ~0.80 | Vòng cơ bản: đánh thường sạc MP → S1 kết liễu | ~90%+ (band farm) |
| 2 | Song Yêu | 1× Linh Quy + 1× Thanh Vũ Linh Điểu | ~0.88 | **Ưu tiên hạ DPS (Điểu) trước**, chịu đòn từ Quy | ~80–85% |
| 3 | Lạc Đạo Kiếm Tu (tinh anh) | 1× Tán Tu Kiếm Khách **(tinh anh, Cuồng Bạo)** + 1× Điểu | ~1.00–1.05 | Kết liễu nhanh trước khi Kiếm Khách <40% HP cuồng hoá; cân nhịp S1 | ~40–50% (cần chiến thuật) |
| 4 | **BOSS: Hắc Phong Lang Vương** | 1× Boss (Mộc, 2 pha) | τ_ATK 1.10 + đệm HP | Né/đệm quanh telegraph; dồn burst pha 2; **mang S1 hệ Kim (+10%)** | ~25–30% (first-clear "khó mà làm được") |

\* Win-rate đọc từ **band đã có trong `balance-sheet.md`** (Scenario 1b: τ 0.80→~93%, τ 0.90→76%,
τ 1.00→~50%, τ 1.10→~25%), scale-invariant nên áp cho R1. **Không chạy sim mới** (đúng yêu cầu).

---

## 5. Kiểm chứng balance (illustrative, không sim mới)

- **Nhịp TTK nền:** trận cân sức R1 ≈ **8.7 round** (`balance-sheet §1`, R1 vs R1 win 50.6%, TTK 8.7).
  Các trận τ<1 (trận 1–2) ngắn hơn & người chơi ưu thế; trận 3–4 kéo dài & cần chiến thuật.
- **Boss sanity-check (công thức CHỐT):** S1 người chơi (ATK 115, coef 3.0) vs boss DEF 54.
  DEF_ref(attacker) ở R1 = 45 → `DR = 54/(54+2.0×45) = 0.375`. S1 dmg nền ≈ `115×3.0×(1−0.375) ≈ 216`;
  **+10% khắc hệ Kim→Mộc ≈ 237**; nhân Crit kỳ vọng (18%×2.2) ≈ ×1.22 → ~289/phát S1 (trước variance).
  Boss 1,610 HP → ~ dồn S1 mỗi 2 lượt + đánh thường xen giữa → hạ trong ~11–13 round (có telegraph để
  né bớt). Kéo dài hơn mob thường để **đủ không gian chuyển pha ở 50% HP** → thiết kế 2 pha hoạt động.
- **Outlier/cờ đỏ:** đệm HP boss ×1.35 là con số pacing **tôi tự đặt**, chưa qua sim riêng → nếu
  playtest thấy boss lê thê (>15 round) hoặc hụt burst pha 2, **hạ ×1.35 → ×1.2** (lever 1 dòng).
  Không đụng công thức/đường cong cảnh giới.

---

## 6. Loại thưởng (CHỈ nêu LOẠI — giá trị thuộc economy)

> Tên tài nguyên lấy đúng từ `docs/economy/resources.md` (các tên là **nhãn placeholder** economy
> dùng, chờ `xianxia-narrative-writer` đặt tên chính thức). **Giá trị số = `game-economy-designer`
> (ECON-3)** — không định ở đây.

| Nguồn thưởng | Loại thưởng (theo `resources.md`) |
|---|---|
| Thắng mỗi trận (farm lặp) | **Linh Nguyên Đột Phá** (tài nguyên đột phá, active top-up) + **exp bonus** (progression) |
| Thắng boss | Linh Nguyên Đột Phá (mớ lớn hơn) + **Khí Vận điểm** (Cơ Duyên) |
| **First-time-clear bonus** (1 lần) | **Hộ Đạo Phù** và/hoặc **Định Tâm Đan** (vật phẩm hộ đạo cơ bản — `resources.md §3`) + 1 cục Linh Nguyên Đột Phá + Khí Vận điểm |

- First-clear **KHÔNG** cấp buff combat vĩnh viễn (giữ đúng `skills.md §CB-4` — tránh phình sức mạnh
  ngoài đường cong cảnh giới). Chỉ thưởng tài nguyên progression/economy.

---

## 7. Ngoài phạm vi (bàn giao)

- **Giá trị số của mọi thưởng** (bao nhiêu ĐP/Khí Vận/đan/phù) → `game-economy-designer` (ECON-3).
- **Tên chính thức + flavor** địa danh "Thanh Vụ Lâm", quái, boss, dòng thoại → `xianxia-narrative-writer`.
- **Đường cong exp/điều kiện đột phá** → `cultivation-progression-designer` (tôi chỉ tiêu thụ stat R1).
- **Lưu ý thiết kế cho founder:** đề xuất ban đầu của brief ("boss = 150–200% stat người chơi") **vượt
  xa** band Boss đã chốt trong `balance-sheet.md` (Boss Giới τ 1.20–1.30, win 3–11%; 150–200% ≈ τ 1.5–2.0
  là chưa từng sim và sẽ **wall** người chơi R1). Tôi dùng **τ 1.10** cho boss khu-vực đầu tiên để giữ
  first-clear khả thi. Nếu founder muốn boss gắt hơn, nâng dần trong band 1.15→1.25 và re-sim trước khi lock.

---

## Changelog
- 2026-12-04: Khởi tạo folder `docs/content/` + file đầu tiên. Thiết kế khu Thí Luyện mẫu R1 Luyện Khí
  "Thanh Vụ Lâm": 3 loại quái (Linh Quy tank Thổ / Linh Điểu DPS Mộc / Kiếm Khách cân bằng Kim) + boss
  Hắc Phong Lang Vương (Mộc, 2 pha, τ_ATK 1.10), 4 trận khó dần. Stat neo baseline R1 t1 + τ theo
  `damage-formula §5`; win-rate đọc từ band `balance-sheet` (không sim mới). Thưởng chỉ nêu LOẠI (theo
  `resources.md`), flag giá trị cho economy. Mọi số illustrative — founder tự mở rộng trận/khu vực sau.
