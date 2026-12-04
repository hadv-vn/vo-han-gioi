# Combat — Hệ thống Kỹ năng & Linh Lực (Path LUYỆN KHÍ)

> Chủ sở hữu: `combat-designer`. Neo GDD `docs/progression/core-loop-and-realms.md`, lore `lore/01-realms-lore.md`.
> **⚠️ Số liệu ILLUSTRATIVE — cần playtest.** Xem công thức sát thương ở `damage-formula.md`.
> Chỉ path **Luyện Khí** (Roadmap GDD build path 1 trước).

---

## CB-5 — Hồ sơ stat path Luyện Khí

GDD flavor: *"thiên về linh lực / sát thương kỹ năng / tầm xa"*. Hồ sơ so với baseline trung tính
(sẽ dùng để đối chiếu khi build Luyện Thể = HP/DEF cao sau này):

| Trục | Luyện Khí | Ghi chú |
|---|---|---|
| ATK (Linh Công) | **Cao** (×1.15 baseline) | sát thương kỹ năng là bản sắc |
| MP (Linh Lực) + hồi phục | **Cao** | dùng nhiều skill/trận, resource-heavy |
| SPD | Trung bình–cao | tầm xa, ra đòn sớm |
| HP | **Thấp** (×0.85) | "pháp sư giấy" — phải kiểm soát cự ly/shield |
| DEF | Thấp–trung bình | — |
| Crit | Trung bình | — |

> Base ở `damage-formula.md §1` (HP 1000 / ATK 100…) là **baseline trung tính**. Khi áp hồ sơ Luyện Khí:
> `HP_LK = 1000×0.85 = 850`, `ATK_LK = 100×1.15 = 115` (các path khác lệch theo hướng của mình). Round
> này chỉ có Luyện Khí nên sim dùng baseline trung tính cho sạch; hồ sơ lệch này áp khi có ≥2 path để so.

---

## Hệ thống Linh Lực (MP) — resource trong trận

> **Quyết định: chi phí skill = % MP tối đa (KHÔNG phải giá trị tuyệt đối).** Lý do: MP tối đa scale
> `Γ^PL` theo cảnh giới; nếu chi phí là % thì **nền kinh tế linh lực trong trận bất biến theo cảnh giới**
> → balance 1 lần đúng mọi cảnh giới (không phải chỉnh lại chi phí từng R). Đây là resource gameplay
> thuần (KHÔNG phải giá trị kinh tế — economy không cần định giá cái này).

| Thông số | Giá trị (illustrative) | Ghi chú |
|---|---|---|
| MP tối đa | `100 × Γ^PL` | scale như ATK/HP |
| MP đầu trận | 50 % MP tối đa | không mở trận bằng ult ngay |
| Hồi MP mỗi lượt | +12 % MP tối đa | nền tảng nhịp skill |
| Hồi MP khi đánh thường | +8 % MP tối đa | thưởng cho việc "sạc" giữa combo |

---

## Bộ skill (5 slot: 4 chủ động + 1 tối hậu)

> Giới hạn **4 skill + 1 ultimate** để combat không rối (nguyên tắc). Mỗi slot có thể hoán công pháp
> (mở theo cảnh giới). Dưới đây là **khuôn mẫu 1 công pháp/slot** để balance; content team mint thêm
> công pháp cùng khung.

| Slot | Tên khuôn (lore đặt chính thức) | Loại | Coef | Chi phí MP | Cooldown | Hệ | Ghi chú |
|---|---|---|---|---|---|---|---|
| Đánh thường | Linh Khí Trảm | Đơn, công | 1.2 | **−8 %** (HỒI) | 0 | theo hệ nhân vật | sạc MP, không CD |
| S1 | Ngũ Hành Phù | Đơn, nuke | 3.0 | 35 % | 2 lượt | chọn hệ | sát thương dồn chủ lực |
| S2 | Liệt Diện Thuật | Diện rộng | 1.9 (toàn địch) | 45 % | 3 lượt | chọn hệ | AoE, dọn quái thường |
| S3 | Hộ Thân Linh Thuẫn | Phòng (shield) | — | 30 % | 4 lượt | vô hệ | shield = 20 % HP tối đa, 2 lượt |
| S4 | (linh hoạt) Trói/Debuff | Debuff | 0.8 + hiệu ứng | 40 % | 3 lượt | chọn hệ | vd giảm 20% SPD/câm skill 1 lượt |
| **Ultimate** | Thiên Linh Nhất Kích | Đơn, bạo phát | **5.2** | 70 % | 5 lượt | chọn hệ | mở từ R3 (Kim Đan) — xem gate skill |

### Quy tắc cooldown
- Tính theo **số lượt**, KHÔNG thời gian thực.
- **Ultimate có CD khởi đầu trận = 1** (không mở trận bằng ult; cần sạc + 1 lượt). S1–S4 sẵn sàng từ lượt 1.
- Hiệu ứng giảm/tăng CD (haste / làm chậm địch) cộng/trừ số lượt, sàn CD = 0 (không âm).

### Phân biệt skill chủ động vs proc pháp bảo (passive)
- **Skill chủ động** (bảng trên): người chơi CHỌN, tốn MP, có CD.
- **Proc pháp bảo** (passive từ trang bị): tự kích hoạt theo % hoặc điều kiện (vd "15% khi đánh thường
  thêm 1 đòn Kim"), KHÔNG tốn MP, KHÔNG người chơi điều khiển. **Hai loại tách bạch khi balance** —
  proc phải tính vào DPS nền của trang bị (economy/itemization định nghĩa nguồn), không nhầm với skill.

### Mở skill theo cảnh giới (đồng bộ nhịp đột phá — khiến đột phá "có cảm giác mạnh lên")
| Mốc | Mở | Lý do nhịp |
|---|---|---|
| R1 (Luyện Khí) | Đánh thường + S1 | đủ chơi vòng cơ bản |
| R2 (Trúc Cơ) | S2 (AoE) | bắt đầu gặp nhóm quái |
| R3 (Kim Đan) | **Ultimate** | "kết đan" = mở chiêu tối hậu (khớp lore Kim Đan "một niệm thần thông") |
| R4 (Nguyên Anh) | S3 (shield) | trước cổng phi thăng, cần sống sót |
| R5+ | slot S4 + hoán công pháp | mỗi Giới mở công pháp hệ mới |

> Đây là cách đột phá **đại cảnh giới** tạo cao trào combat (ngoài cú tăng stat mượt): mở *năng lực mới*,
> không chỉ số lớn hơn. Khớp CB-1 (đại cảnh giới = power tier mới *về cả kit*).

---

## CB-3 + CB-4 — Gate vào Thí luyện & điều kiện thắng

### CB-3 — Cổng mở theo đúng mốc cảnh giới
- **Thí luyện của một Giới mở khi người chơi đạt đại cảnh giới đầu của Giới đó** (Tu Chân R1, Linh R5,
  Tiên R9, Thần R13, Hỗn Độn R17, Hồng Mông R21, Bản Nguyên R25). Khớp world-gating của GDD.
- Trong mỗi Giới, ải xếp theo đại cảnh giới: ải cho R`k` tuned ở `τ` quanh cảnh giới R`k` **của chính
  người chơi** (KHÔNG bắt đánh địch cao cảnh giới hơn — xem damage-formula §5). Nhờ vậy **first-time-clear
  khả thi đúng lúc đạt cảnh giới**.

| Loại ải | `τ` địch (ở cảnh giới người chơi) | Win-rate mục tiêu | Mục đích |
|---|---|---|---|
| Thí luyện cốt truyện (first-clear) | 0.90–0.94 | ~65–76 % | "khó mà làm được" đúng lúc đạt mốc |
| Ải farm lặp | 0.80 | ~93 % | cày thưởng nhanh |
| Ải tinh anh | 1.10 | ~25 % (cần build/ngũ hành) | thử thách chủ động |
| Boss Giới | 1.20–1.30 + cơ chế pha | ~3–11 %, chiến thuật | cao trào (enemy-ai.md) |

> Số win-rate theo sim HIGH-VARIANCE (crit 18%/×2.2, var ±18% — founder chốt 2026-11-29). Chi tiết
> `balance-sheet.md §2`.

### CB-4 — Thắng có cần buff/điều kiện combat đặc biệt không?
**KHÔNG.** Điều kiện vào & thắng thí luyện cốt truyện = **chỉ cần đủ cảnh giới** (gate sạch theo R). Lý
do: giữ first-time-clear *khả thi ngay khi đạt mốc* (không chặn tiến độ bằng yêu cầu build phức tạp).
- First-clear **thưởng 1 lần** (progression) — *loại* thưởng do GDD, *giá trị* do economy (ECON-3). Về
  phía combat: **không** cấp buff combat vĩnh viễn từ first-clear (tránh phình sức mạnh ngoài đường cong
  cảnh giới). Nếu founder muốn first-clear cho buff combat nhỏ (vd +2% ATK vĩnh viễn/ải lớn) → phải đưa
  vào đường cong sức mạnh (progression) để không lệch scaling. Mặc định: **không**.
- Ải **tinh anh/boss** (không bắt buộc tiến độ) MỚI yêu cầu chiến thuật (ngũ hành đúng, né pha boss) —
  đó là nội dung tuỳ chọn, không phải gate tiến độ.

---

## Ngoài phạm vi
- Giá trị thưởng thí luyện/first-clear, giá linh lực/vật phẩm hồi MP → `game-economy-designer` (ECON-3).
- Tên công pháp chính thức & flavor → `xianxia-narrative-writer` (tôi đặt tên khuôn tạm).
- CB-6/CB-8 (Dị Nhân, multi-path) → chưa thiết kế (xem `balance-sheet.md §Ngoài phạm vi`).
