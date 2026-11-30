# Combat — Bảng Chỉ Số Đầy Đủ Theo Tầng (Full Stat Progression) — Path LUYỆN KHÍ

> Chủ sở hữu: `combat-designer`. **Bảng ĐẦY ĐỦ từng tầng, R0→R28** (khác `character-stats.md` tóm tắt 4
> mốc, và `sample-character-sheet.md` snapshot 1 điểm).
>
> **⚠️ MỌI SỐ ILLUSTRATIVE — cần playtest.** Sinh tự động bằng script (không tính tay) theo công thức CHỐT:
> ```
> Stat = base_LK × Γ^PL ;  PL = (R−1) + (t_eff−1)/9 ;  t_eff = min(t, 9) ;  Γ = 1.40
> base_LK (R1t1): HP 850 / ATK 115 / DEF 45 / MP 120 / SPD 110 (SPD dùng Γ_spd=1.05)
> cₜ = Γ^(t/9) − Γ^((t−1)/9)   (đóng góp tăng trưởng của tầng t, % của base đại cảnh giới)
> ```
> - Tên cảnh giới R1–R28 lấy ĐÚNG từ `lore/01-realms-lore.md`.
> - Bảng CHUẨN này giả định KHÔNG đi tầng sâu (chỉ t1–9). Tầng sâu/Cực Cảnh (t10–36) + Cơ Duyên: xem
>   `character-stats.md §5.5`.
> - % cố định (ngoài bảng): Crit Rate 18%, Crit DMG ×2.2, Kháng ngũ hành 0, ACC/DODGE = 100×1.05^PL.

## Giải nghĩa 2 cột tăng trưởng (founder xác nhận 2026-11-29)
- **cₜ (%)** = hệ số tăng trưởng của tầng t (% của base đại cảnh giới). Dòng **t=1** đánh dấu "⟵ tầng mở
  đầu": đây là tầng khởi đầu cảnh giới MỚI — **cú nhảy VÀO cảnh giới này** là *Breakthrough Bonus của R−1*
  (xem dòng t=9 của cảnh giới trước), KHÔNG phải một bước nội bộ. Trong một đại cảnh giới, **Σ cₜ (t=1..9)
  = +40%**.
- **Breakthrough Bonus (%)** = tổng Σcₜ(1..9) = **+40%**, CHỈ hiển thị ở dòng **t=9** — là hệ số tăng
  trưởng áp dụng khi **đột phá đại cảnh giới** (R t9 → R+1 t1). Đây = đúng bước nhảy ×1.40 của `Γ^PL`
  (re-express, KHÔNG cộng chồng — xem `character-stats.md §5.5`).

## ⚠️ Baseline Phàm Giới (R0) — founder CHỐT 2026-11-30
Founder chốt R0 = Khai Linh **HP 100 / ATK 10 / DEF 10 / MP 50** (bộ founder tự ghi). **Bỏ baseline PL
cũ** (Phàm Thể PL=−2, Khai Linh PL=−1). Hệ quả cần nắm rõ:
- **R0 KHÔNG còn nằm trên đường cong `Γ^PL` liên tục cùng ladder.** Đây là **baseline tutorial độc lập**:
  "người thường" yếu hơn NHIỀU so với tu sĩ Luyện Khí t1 (đúng tinh thần pre-cultivation của GDD
  `core-loop-and-realms.md`), không phải 1 bước `Γ^PL` thường.
- **Tỉ lệ nhảy R0 → R1 t1** (verify số): HP 100→850 (**×8.5**), ATK 10→115 (**×11.5**), DEF 10→45
  (**×4.5**), MP 50→120 (**×2.4**), SPD 96→110 (×1.15). **Nhận định:** bước nhảy lớn (≈×8–11 ở HP/ATK)
  nhưng hợp lý cho combat tutorial — phàm nhân KHÔNG vô dụng (vẫn đánh được quái R0-tier cùng mốc), mà
  cú đột phá vào Luyện Khí t1 "nặng ký" rõ (đúng ý nghĩa khai mở tu luyện đầu game). Vì R0 tách khỏi
  `Γ^PL`, **địch R0-tier phải tự đặt quanh mốc 100/10/10/50**, KHÔNG suy ra từ `Γ^PL`.
- **SPD=96 là lựa chọn của combat** (≈87% SPD R1 t1 = 110), founder không ghi SPD cho R0 — đặt hơi chậm
  hơn tu sĩ t1 cho nhất quán "người thường chậm hơn". R0 không có cₜ/Breakthrough Bonus (ngoài ladder).
- **R0 hiện chỉ 1 mốc (Khai Linh).** Founder có phác "Khai Linh tầng 2, 3…" nhưng để trống số → coi là
  **mở rộng tương lai**, không tự điền.

## Bảng đầy đủ (R0 + R1..R28 × 9 tầng)

| Giới | R | Cảnh giới | Tầng | HP | ATK | DEF | MP | SPD | cₜ (%) | Breakthrough Bonus (%) | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Phàm Giới (R0) | R0 | Khai Linh | - | 100 | 10 | 10 | 50 | 96 | — | — | baseline tutorial (founder chốt; SPD=96 do combat chọn — xem ghi chú) |
| Tu Chân Giới | R1 | Luyện Khí | 1 | 850 | 115 | 45 | 120 | 110 | 3.81% ⟵ tầng mở đầu | — | tầng đầu game (vào từ Khai Linh R0) |
| Tu Chân Giới | R1 | Luyện Khí | 2 | 882 | 119 | 47 | 125 | 111 | 3.95% | — |  |
| Tu Chân Giới | R1 | Luyện Khí | 3 | 916 | 124 | 48 | 129 | 111 | 4.11% | — |  |
| Tu Chân Giới | R1 | Luyện Khí | 4 | 951 | 129 | 50 | 134 | 112 | 4.26% | — |  |
| Tu Chân Giới | R1 | Luyện Khí | 5 | 987 | 134 | 52 | 139 | 112 | 4.42% | — |  |
| Tu Chân Giới | R1 | Luyện Khí | 6 | 1,025 | 139 | 54 | 145 | 113 | 4.59% | — |  |
| Tu Chân Giới | R1 | Luyện Khí | 7 | 1,064 | 144 | 56 | 150 | 114 | 4.77% | — |  |
| Tu Chân Giới | R1 | Luyện Khí | 8 | 1,104 | 149 | 58 | 156 | 114 | 4.95% | — |  |
| Tu Chân Giới | R1 | Luyện Khí | 9 | 1,146 | 155 | 61 | 162 | 115 | 5.14% | +40.0% → R2 t1 | Viên Mãn → đột phá |
| Tu Chân Giới | R2 | Trúc Cơ | 1 | 1,190 | 161 | 63 | 168 | 116 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R1) |
| Tu Chân Giới | R2 | Trúc Cơ | 2 | 1,235 | 167 | 65 | 174 | 116 | 3.95% | — |  |
| Tu Chân Giới | R2 | Trúc Cơ | 3 | 1,282 | 173 | 68 | 181 | 117 | 4.11% | — |  |
| Tu Chân Giới | R2 | Trúc Cơ | 4 | 1,331 | 180 | 70 | 188 | 117 | 4.26% | — |  |
| Tu Chân Giới | R2 | Trúc Cơ | 5 | 1,382 | 187 | 73 | 195 | 118 | 4.42% | — |  |
| Tu Chân Giới | R2 | Trúc Cơ | 6 | 1,435 | 194 | 76 | 203 | 119 | 4.59% | — |  |
| Tu Chân Giới | R2 | Trúc Cơ | 7 | 1,489 | 201 | 79 | 210 | 119 | 4.77% | — |  |
| Tu Chân Giới | R2 | Trúc Cơ | 8 | 1,546 | 209 | 82 | 218 | 120 | 4.95% | — |  |
| Tu Chân Giới | R2 | Trúc Cơ | 9 | 1,605 | 217 | 85 | 227 | 121 | 5.14% | +40.0% → R3 t1 | Viên Mãn → đột phá |
| Tu Chân Giới | R3 | Kim Đan | 1 | 1,666 | 225 | 88 | 235 | 121 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R2) |
| Tu Chân Giới | R3 | Kim Đan | 2 | 1,729 | 234 | 92 | 244 | 122 | 3.95% | — |  |
| Tu Chân Giới | R3 | Kim Đan | 3 | 1,795 | 243 | 95 | 253 | 123 | 4.11% | — |  |
| Tu Chân Giới | R3 | Kim Đan | 4 | 1,864 | 252 | 99 | 263 | 123 | 4.26% | — |  |
| Tu Chân Giới | R3 | Kim Đan | 5 | 1,935 | 262 | 102 | 273 | 124 | 4.42% | — |  |
| Tu Chân Giới | R3 | Kim Đan | 6 | 2,008 | 272 | 106 | 284 | 125 | 4.59% | — |  |
| Tu Chân Giới | R3 | Kim Đan | 7 | 2,085 | 282 | 110 | 294 | 125 | 4.77% | — |  |
| Tu Chân Giới | R3 | Kim Đan | 8 | 2,164 | 293 | 115 | 306 | 126 | 4.95% | — |  |
| Tu Chân Giới | R3 | Kim Đan | 9 | 2,247 | 304 | 119 | 317 | 127 | 5.14% | +40.0% → R4 t1 | Viên Mãn → đột phá |
| Tu Chân Giới | R4 | Nguyên Anh | 1 | 2,332 | 316 | 123 | 329 | 127 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R3) |
| Tu Chân Giới | R4 | Nguyên Anh | 2 | 2,421 | 328 | 128 | 342 | 128 | 3.95% | — |  |
| Tu Chân Giới | R4 | Nguyên Anh | 3 | 2,513 | 340 | 133 | 355 | 129 | 4.11% | — |  |
| Tu Chân Giới | R4 | Nguyên Anh | 4 | 2,609 | 353 | 138 | 368 | 129 | 4.26% | — |  |
| Tu Chân Giới | R4 | Nguyên Anh | 5 | 2,709 | 366 | 143 | 382 | 130 | 4.42% | — |  |
| Tu Chân Giới | R4 | Nguyên Anh | 6 | 2,812 | 380 | 149 | 397 | 131 | 4.59% | — |  |
| Tu Chân Giới | R4 | Nguyên Anh | 7 | 2,919 | 395 | 155 | 412 | 132 | 4.77% | — |  |
| Tu Chân Giới | R4 | Nguyên Anh | 8 | 3,030 | 410 | 160 | 428 | 132 | 4.95% | — |  |
| Tu Chân Giới | R4 | Nguyên Anh | 9 | 3,146 | 426 | 167 | 444 | 133 | 5.14% | +40.0% → R5 t1 | Viên Mãn → đột phá |
| Linh Giới | R5 | Hóa Thần | 1 | 3,265 | 442 | 173 | 461 | 134 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R4) |
| Linh Giới | R5 | Hóa Thần | 2 | 3,390 | 459 | 179 | 479 | 134 | 3.95% | — |  |
| Linh Giới | R5 | Hóa Thần | 3 | 3,519 | 476 | 186 | 497 | 135 | 4.11% | — |  |
| Linh Giới | R5 | Hóa Thần | 4 | 3,653 | 494 | 193 | 516 | 136 | 4.26% | — |  |
| Linh Giới | R5 | Hóa Thần | 5 | 3,792 | 513 | 201 | 535 | 137 | 4.42% | — |  |
| Linh Giới | R5 | Hóa Thần | 6 | 3,937 | 533 | 208 | 556 | 137 | 4.59% | — |  |
| Linh Giới | R5 | Hóa Thần | 7 | 4,086 | 553 | 216 | 577 | 138 | 4.77% | — |  |
| Linh Giới | R5 | Hóa Thần | 8 | 4,242 | 574 | 225 | 599 | 139 | 4.95% | — |  |
| Linh Giới | R5 | Hóa Thần | 9 | 4,404 | 596 | 233 | 622 | 140 | 5.14% | +40.0% → R6 t1 | Viên Mãn → đột phá |
| Linh Giới | R6 | Luyện Hư | 1 | 4,572 | 618 | 242 | 645 | 140 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R5) |
| Linh Giới | R6 | Luyện Hư | 2 | 4,746 | 642 | 251 | 670 | 141 | 3.95% | — |  |
| Linh Giới | R6 | Luyện Hư | 3 | 4,926 | 667 | 261 | 695 | 142 | 4.11% | — |  |
| Linh Giới | R6 | Luyện Hư | 4 | 5,114 | 692 | 271 | 722 | 143 | 4.26% | — |  |
| Linh Giới | R6 | Luyện Hư | 5 | 5,309 | 718 | 281 | 749 | 143 | 4.42% | — |  |
| Linh Giới | R6 | Luyện Hư | 6 | 5,511 | 746 | 292 | 778 | 144 | 4.59% | — |  |
| Linh Giới | R6 | Luyện Hư | 7 | 5,721 | 774 | 303 | 808 | 145 | 4.77% | — |  |
| Linh Giới | R6 | Luyện Hư | 8 | 5,939 | 804 | 314 | 838 | 146 | 4.95% | — |  |
| Linh Giới | R6 | Luyện Hư | 9 | 6,165 | 834 | 326 | 870 | 147 | 5.14% | +40.0% → R7 t1 | Viên Mãn → đột phá |
| Linh Giới | R7 | Hợp Thể | 1 | 6,400 | 866 | 339 | 904 | 147 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R6) |
| Linh Giới | R7 | Hợp Thể | 2 | 6,644 | 899 | 352 | 938 | 148 | 3.95% | — |  |
| Linh Giới | R7 | Hợp Thể | 3 | 6,897 | 933 | 365 | 974 | 149 | 4.11% | — |  |
| Linh Giới | R7 | Hợp Thể | 4 | 7,160 | 969 | 379 | 1,011 | 150 | 4.26% | — |  |
| Linh Giới | R7 | Hợp Thể | 5 | 7,432 | 1,006 | 393 | 1,049 | 151 | 4.42% | — |  |
| Linh Giới | R7 | Hợp Thể | 6 | 7,716 | 1,044 | 408 | 1,089 | 151 | 4.59% | — |  |
| Linh Giới | R7 | Hợp Thể | 7 | 8,010 | 1,084 | 424 | 1,131 | 152 | 4.77% | — |  |
| Linh Giới | R7 | Hợp Thể | 8 | 8,315 | 1,125 | 440 | 1,174 | 153 | 4.95% | — |  |
| Linh Giới | R7 | Hợp Thể | 9 | 8,631 | 1,168 | 457 | 1,219 | 154 | 5.14% | +40.0% → R8 t1 | Viên Mãn → đột phá |
| Linh Giới | R8 | Đại Thừa | 1 | 8,960 | 1,212 | 474 | 1,265 | 155 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R7) |
| Linh Giới | R8 | Đại Thừa | 2 | 9,301 | 1,258 | 492 | 1,313 | 156 | 3.95% | — |  |
| Linh Giới | R8 | Đại Thừa | 3 | 9,656 | 1,306 | 511 | 1,363 | 156 | 4.11% | — |  |
| Linh Giới | R8 | Đại Thừa | 4 | 10,024 | 1,356 | 531 | 1,415 | 157 | 4.26% | — |  |
| Linh Giới | R8 | Đại Thừa | 5 | 10,405 | 1,408 | 551 | 1,469 | 158 | 4.42% | — |  |
| Linh Giới | R8 | Đại Thừa | 6 | 10,802 | 1,461 | 572 | 1,525 | 159 | 4.59% | — |  |
| Linh Giới | R8 | Đại Thừa | 7 | 11,213 | 1,517 | 594 | 1,583 | 160 | 4.77% | — |  |
| Linh Giới | R8 | Đại Thừa | 8 | 11,640 | 1,575 | 616 | 1,643 | 161 | 4.95% | — |  |
| Linh Giới | R8 | Đại Thừa | 9 | 12,084 | 1,635 | 640 | 1,706 | 162 | 5.14% | +40.0% → R9 t1 | Viên Mãn → đột phá |
| Tiên Giới | R9 | Chân Tiên | 1 | 12,544 | 1,697 | 664 | 1,771 | 163 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R8) |
| Tiên Giới | R9 | Chân Tiên | 2 | 13,022 | 1,762 | 689 | 1,838 | 163 | 3.95% | — |  |
| Tiên Giới | R9 | Chân Tiên | 3 | 13,518 | 1,829 | 716 | 1,908 | 164 | 4.11% | — |  |
| Tiên Giới | R9 | Chân Tiên | 4 | 14,033 | 1,899 | 743 | 1,981 | 165 | 4.26% | — |  |
| Tiên Giới | R9 | Chân Tiên | 5 | 14,568 | 1,971 | 771 | 2,057 | 166 | 4.42% | — |  |
| Tiên Giới | R9 | Chân Tiên | 6 | 15,123 | 2,046 | 801 | 2,135 | 167 | 4.59% | — |  |
| Tiên Giới | R9 | Chân Tiên | 7 | 15,699 | 2,124 | 831 | 2,216 | 168 | 4.77% | — |  |
| Tiên Giới | R9 | Chân Tiên | 8 | 16,297 | 2,205 | 863 | 2,301 | 169 | 4.95% | — |  |
| Tiên Giới | R9 | Chân Tiên | 9 | 16,917 | 2,289 | 896 | 2,388 | 170 | 5.14% | +40.0% → R10 t1 | Viên Mãn → đột phá |
| Tiên Giới | R10 | Thiên Tiên | 1 | 17,562 | 2,376 | 930 | 2,479 | 171 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R9) |
| Tiên Giới | R10 | Thiên Tiên | 2 | 18,231 | 2,467 | 965 | 2,574 | 172 | 3.95% | — |  |
| Tiên Giới | R10 | Thiên Tiên | 3 | 18,925 | 2,560 | 1,002 | 2,672 | 173 | 4.11% | — |  |
| Tiên Giới | R10 | Thiên Tiên | 4 | 19,646 | 2,658 | 1,040 | 2,774 | 173 | 4.26% | — |  |
| Tiên Giới | R10 | Thiên Tiên | 5 | 20,395 | 2,759 | 1,080 | 2,879 | 174 | 4.42% | — |  |
| Tiên Giới | R10 | Thiên Tiên | 6 | 21,172 | 2,864 | 1,121 | 2,989 | 175 | 4.59% | — |  |
| Tiên Giới | R10 | Thiên Tiên | 7 | 21,978 | 2,974 | 1,164 | 3,103 | 176 | 4.77% | — |  |
| Tiên Giới | R10 | Thiên Tiên | 8 | 22,815 | 3,087 | 1,208 | 3,221 | 177 | 4.95% | — |  |
| Tiên Giới | R10 | Thiên Tiên | 9 | 23,684 | 3,204 | 1,254 | 3,344 | 178 | 5.14% | +40.0% → R11 t1 | Viên Mãn → đột phá |
| Tiên Giới | R11 | Kim Tiên | 1 | 24,587 | 3,326 | 1,302 | 3,471 | 179 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R10) |
| Tiên Giới | R11 | Kim Tiên | 2 | 25,523 | 3,453 | 1,351 | 3,603 | 180 | 3.95% | — |  |
| Tiên Giới | R11 | Kim Tiên | 3 | 26,496 | 3,585 | 1,403 | 3,741 | 181 | 4.11% | — |  |
| Tiên Giới | R11 | Kim Tiên | 4 | 27,505 | 3,721 | 1,456 | 3,883 | 182 | 4.26% | — |  |
| Tiên Giới | R11 | Kim Tiên | 5 | 28,553 | 3,863 | 1,512 | 4,031 | 183 | 4.42% | — |  |
| Tiên Giới | R11 | Kim Tiên | 6 | 29,640 | 4,010 | 1,569 | 4,185 | 184 | 4.59% | — |  |
| Tiên Giới | R11 | Kim Tiên | 7 | 30,769 | 4,163 | 1,629 | 4,344 | 185 | 4.77% | — |  |
| Tiên Giới | R11 | Kim Tiên | 8 | 31,941 | 4,321 | 1,691 | 4,509 | 186 | 4.95% | — |  |
| Tiên Giới | R11 | Kim Tiên | 9 | 33,158 | 4,486 | 1,755 | 4,681 | 187 | 5.14% | +40.0% → R12 t1 | Viên Mãn → đột phá |
| Tiên Giới | R12 | Thái Ất | 1 | 34,421 | 4,657 | 1,822 | 4,859 | 188 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R11) |
| Tiên Giới | R12 | Thái Ất | 2 | 35,733 | 4,834 | 1,892 | 5,045 | 189 | 3.95% | — |  |
| Tiên Giới | R12 | Thái Ất | 3 | 37,094 | 5,019 | 1,964 | 5,237 | 190 | 4.11% | — |  |
| Tiên Giới | R12 | Thái Ất | 4 | 38,507 | 5,210 | 2,039 | 5,436 | 191 | 4.26% | — |  |
| Tiên Giới | R12 | Thái Ất | 5 | 39,974 | 5,408 | 2,116 | 5,643 | 192 | 4.42% | — |  |
| Tiên Giới | R12 | Thái Ất | 6 | 41,496 | 5,614 | 2,197 | 5,858 | 193 | 4.59% | — |  |
| Tiên Giới | R12 | Thái Ất | 7 | 43,077 | 5,828 | 2,281 | 6,081 | 194 | 4.77% | — |  |
| Tiên Giới | R12 | Thái Ất | 8 | 44,718 | 6,050 | 2,367 | 6,313 | 195 | 4.95% | — |  |
| Tiên Giới | R12 | Thái Ất | 9 | 46,421 | 6,281 | 2,458 | 6,554 | 196 | 5.14% | +40.0% → R13 t1 | Viên Mãn → đột phá |
| Thần Giới | R13 | Thần Nhân | 1 | 48,190 | 6,520 | 2,551 | 6,803 | 198 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R12) |
| Thần Giới | R13 | Thần Nhân | 2 | 50,026 | 6,768 | 2,648 | 7,062 | 199 | 3.95% | — |  |
| Thần Giới | R13 | Thần Nhân | 3 | 51,931 | 7,026 | 2,749 | 7,331 | 200 | 4.11% | — |  |
| Thần Giới | R13 | Thần Nhân | 4 | 53,909 | 7,294 | 2,854 | 7,611 | 201 | 4.26% | — |  |
| Thần Giới | R13 | Thần Nhân | 5 | 55,963 | 7,571 | 2,963 | 7,901 | 202 | 4.42% | — |  |
| Thần Giới | R13 | Thần Nhân | 6 | 58,095 | 7,860 | 3,076 | 8,202 | 203 | 4.59% | — |  |
| Thần Giới | R13 | Thần Nhân | 7 | 60,308 | 8,159 | 3,193 | 8,514 | 204 | 4.77% | — |  |
| Thần Giới | R13 | Thần Nhân | 8 | 62,605 | 8,470 | 3,314 | 8,838 | 205 | 4.95% | — |  |
| Thần Giới | R13 | Thần Nhân | 9 | 64,990 | 8,793 | 3,441 | 9,175 | 206 | 5.14% | +40.0% → R14 t1 | Viên Mãn → đột phá |
| Thần Giới | R14 | Chân Thần | 1 | 67,466 | 9,128 | 3,572 | 9,525 | 207 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R13) |
| Thần Giới | R14 | Chân Thần | 2 | 70,036 | 9,475 | 3,708 | 9,887 | 209 | 3.95% | — |  |
| Thần Giới | R14 | Chân Thần | 3 | 72,704 | 9,836 | 3,849 | 10,264 | 210 | 4.11% | — |  |
| Thần Giới | R14 | Chân Thần | 4 | 75,473 | 10,211 | 3,996 | 10,655 | 211 | 4.26% | — |  |
| Thần Giới | R14 | Chân Thần | 5 | 78,348 | 10,600 | 4,148 | 11,061 | 212 | 4.42% | — |  |
| Thần Giới | R14 | Chân Thần | 6 | 81,333 | 11,004 | 4,306 | 11,482 | 213 | 4.59% | — |  |
| Thần Giới | R14 | Chân Thần | 7 | 84,431 | 11,423 | 4,470 | 11,920 | 214 | 4.77% | — |  |
| Thần Giới | R14 | Chân Thần | 8 | 87,647 | 11,858 | 4,640 | 12,374 | 215 | 4.95% | — |  |
| Thần Giới | R14 | Chân Thần | 9 | 90,986 | 12,310 | 4,817 | 12,845 | 217 | 5.14% | +40.0% → R15 t1 | Viên Mãn → đột phá |
| Thần Giới | R15 | Thần Vương | 1 | 94,452 | 12,779 | 5,000 | 13,334 | 218 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R14) |
| Thần Giới | R15 | Thần Vương | 2 | 98,050 | 13,266 | 5,191 | 13,842 | 219 | 3.95% | — |  |
| Thần Giới | R15 | Thần Vương | 3 | 101,785 | 13,771 | 5,389 | 14,370 | 220 | 4.11% | — |  |
| Thần Giới | R15 | Thần Vương | 4 | 105,662 | 14,296 | 5,594 | 14,917 | 221 | 4.26% | — |  |
| Thần Giới | R15 | Thần Vương | 5 | 109,688 | 14,840 | 5,807 | 15,485 | 223 | 4.42% | — |  |
| Thần Giới | R15 | Thần Vương | 6 | 113,866 | 15,405 | 6,028 | 16,075 | 224 | 4.59% | — |  |
| Thần Giới | R15 | Thần Vương | 7 | 118,203 | 15,992 | 6,258 | 16,688 | 225 | 4.77% | — |  |
| Thần Giới | R15 | Thần Vương | 8 | 122,706 | 16,601 | 6,496 | 17,323 | 226 | 4.95% | — |  |
| Thần Giới | R15 | Thần Vương | 9 | 127,381 | 17,234 | 6,744 | 17,983 | 227 | 5.14% | +40.0% → R16 t1 | Viên Mãn → đột phá |
| Thần Giới | R16 | Thần Tôn | 1 | 132,233 | 17,890 | 7,001 | 18,668 | 229 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R15) |
| Thần Giới | R16 | Thần Tôn | 2 | 137,270 | 18,572 | 7,267 | 19,379 | 230 | 3.95% | — |  |
| Thần Giới | R16 | Thần Tôn | 3 | 142,499 | 19,279 | 7,544 | 20,118 | 231 | 4.11% | — |  |
| Thần Giới | R16 | Thần Tôn | 4 | 147,927 | 20,014 | 7,831 | 20,884 | 232 | 4.26% | — |  |
| Thần Giới | R16 | Thần Tôn | 5 | 153,563 | 20,776 | 8,130 | 21,679 | 234 | 4.42% | — |  |
| Thần Giới | R16 | Thần Tôn | 6 | 159,412 | 21,568 | 8,439 | 22,505 | 235 | 4.59% | — |  |
| Thần Giới | R16 | Thần Tôn | 7 | 165,485 | 22,389 | 8,761 | 23,363 | 236 | 4.77% | — |  |
| Thần Giới | R16 | Thần Tôn | 8 | 171,789 | 23,242 | 9,095 | 24,253 | 238 | 4.95% | — |  |
| Thần Giới | R16 | Thần Tôn | 9 | 178,333 | 24,127 | 9,441 | 25,176 | 239 | 5.14% | +40.0% → R17 t1 | Viên Mãn → đột phá |
| Hỗn Độn Giới | R17 | Hỗn Nguyên | 1 | 185,126 | 25,046 | 9,801 | 26,135 | 240 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R16) |
| Hỗn Độn Giới | R17 | Hỗn Nguyên | 2 | 192,178 | 26,001 | 10,174 | 27,131 | 241 | 3.95% | — |  |
| Hỗn Độn Giới | R17 | Hỗn Nguyên | 3 | 199,499 | 26,991 | 10,562 | 28,165 | 243 | 4.11% | — |  |
| Hỗn Độn Giới | R17 | Hỗn Nguyên | 4 | 207,098 | 28,019 | 10,964 | 29,237 | 244 | 4.26% | — |  |
| Hỗn Độn Giới | R17 | Hỗn Nguyên | 5 | 214,988 | 29,087 | 11,382 | 30,351 | 245 | 4.42% | — |  |
| Hỗn Độn Giới | R17 | Hỗn Nguyên | 6 | 223,177 | 30,195 | 11,815 | 31,507 | 247 | 4.59% | — |  |
| Hỗn Độn Giới | R17 | Hỗn Nguyên | 7 | 231,679 | 31,345 | 12,265 | 32,708 | 248 | 4.77% | — |  |
| Hỗn Độn Giới | R17 | Hỗn Nguyên | 8 | 240,504 | 32,539 | 12,733 | 33,954 | 249 | 4.95% | — |  |
| Hỗn Độn Giới | R17 | Hỗn Nguyên | 9 | 249,666 | 33,778 | 13,218 | 35,247 | 251 | 5.14% | +40.0% → R18 t1 | Viên Mãn → đột phá |
| Hỗn Độn Giới | R18 | Đại La | 1 | 259,176 | 35,065 | 13,721 | 36,590 | 252 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R17) |
| Hỗn Độn Giới | R18 | Đại La | 2 | 269,049 | 36,401 | 14,244 | 37,983 | 253 | 3.95% | — |  |
| Hỗn Độn Giới | R18 | Đại La | 3 | 279,298 | 37,787 | 14,786 | 39,430 | 255 | 4.11% | — |  |
| Hỗn Độn Giới | R18 | Đại La | 4 | 289,938 | 39,227 | 15,350 | 40,932 | 256 | 4.26% | — |  |
| Hỗn Độn Giới | R18 | Đại La | 5 | 300,983 | 40,721 | 15,934 | 42,492 | 258 | 4.42% | — |  |
| Hỗn Độn Giới | R18 | Đại La | 6 | 312,448 | 42,272 | 16,541 | 44,110 | 259 | 4.59% | — |  |
| Hỗn Độn Giới | R18 | Đại La | 7 | 324,350 | 43,883 | 17,171 | 45,791 | 260 | 4.77% | — |  |
| Hỗn Độn Giới | R18 | Đại La | 8 | 336,706 | 45,554 | 17,826 | 47,535 | 262 | 4.95% | — |  |
| Hỗn Độn Giới | R18 | Đại La | 9 | 349,532 | 47,290 | 18,505 | 49,346 | 263 | 5.14% | +40.0% → R19 t1 | Viên Mãn → đột phá |
| Hỗn Độn Giới | R19 | Hỗn Thiên | 1 | 362,847 | 49,091 | 19,210 | 51,225 | 265 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R18) |
| Hỗn Độn Giới | R19 | Hỗn Thiên | 2 | 376,669 | 50,961 | 19,941 | 53,177 | 266 | 3.95% | — |  |
| Hỗn Độn Giới | R19 | Hỗn Thiên | 3 | 391,018 | 52,902 | 20,701 | 55,203 | 268 | 4.11% | — |  |
| Hỗn Độn Giới | R19 | Hỗn Thiên | 4 | 405,913 | 54,918 | 21,490 | 57,305 | 269 | 4.26% | — |  |
| Hỗn Độn Giới | R19 | Hỗn Thiên | 5 | 421,376 | 57,010 | 22,308 | 59,488 | 271 | 4.42% | — |  |
| Hỗn Độn Giới | R19 | Hỗn Thiên | 6 | 437,427 | 59,181 | 23,158 | 61,754 | 272 | 4.59% | — |  |
| Hỗn Độn Giới | R19 | Hỗn Thiên | 7 | 454,090 | 61,436 | 24,040 | 64,107 | 273 | 4.77% | — |  |
| Hỗn Độn Giới | R19 | Hỗn Thiên | 8 | 471,388 | 63,776 | 24,956 | 66,549 | 275 | 4.95% | — |  |
| Hỗn Độn Giới | R19 | Hỗn Thiên | 9 | 489,345 | 66,206 | 25,907 | 69,084 | 276 | 5.14% | +40.0% → R20 t1 | Viên Mãn → đột phá |
| Hỗn Độn Giới | R20 | Huyền Hoàng | 1 | 507,986 | 68,727 | 26,893 | 71,716 | 278 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R19) |
| Hỗn Độn Giới | R20 | Huyền Hoàng | 2 | 527,337 | 71,346 | 27,918 | 74,448 | 279 | 3.95% | — |  |
| Hỗn Độn Giới | R20 | Huyền Hoàng | 3 | 547,425 | 74,063 | 28,981 | 77,284 | 281 | 4.11% | — |  |
| Hỗn Độn Giới | R20 | Huyền Hoàng | 4 | 568,278 | 76,885 | 30,085 | 80,228 | 283 | 4.26% | — |  |
| Hỗn Độn Giới | R20 | Huyền Hoàng | 5 | 589,926 | 79,813 | 31,231 | 83,284 | 284 | 4.42% | — |  |
| Hỗn Độn Giới | R20 | Huyền Hoàng | 6 | 612,398 | 82,854 | 32,421 | 86,456 | 286 | 4.59% | — |  |
| Hỗn Độn Giới | R20 | Huyền Hoàng | 7 | 635,726 | 86,010 | 33,656 | 89,750 | 287 | 4.77% | — |  |
| Hỗn Độn Giới | R20 | Huyền Hoàng | 8 | 659,943 | 89,286 | 34,938 | 93,168 | 289 | 4.95% | — |  |
| Hỗn Độn Giới | R20 | Huyền Hoàng | 9 | 685,083 | 92,688 | 36,269 | 96,718 | 290 | 5.14% | +40.0% → R21 t1 | Viên Mãn → đột phá |
| Hồng Mông Giới | R21 | Hồng Mông | 1 | 711,180 | 96,218 | 37,651 | 100,402 | 292 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R20) |
| Hồng Mông Giới | R21 | Hồng Mông | 2 | 738,271 | 99,884 | 39,085 | 104,227 | 293 | 3.95% | — |  |
| Hồng Mông Giới | R21 | Hồng Mông | 3 | 766,395 | 103,689 | 40,574 | 108,197 | 295 | 4.11% | — |  |
| Hồng Mông Giới | R21 | Hồng Mông | 4 | 795,589 | 107,639 | 42,119 | 112,319 | 297 | 4.26% | — |  |
| Hồng Mông Giới | R21 | Hồng Mông | 5 | 825,896 | 111,739 | 43,724 | 116,597 | 298 | 4.42% | — |  |
| Hồng Mông Giới | R21 | Hồng Mông | 6 | 857,357 | 115,995 | 45,390 | 121,039 | 300 | 4.59% | — |  |
| Hồng Mông Giới | R21 | Hồng Mông | 7 | 890,017 | 120,414 | 47,119 | 125,649 | 302 | 4.77% | — |  |
| Hồng Mông Giới | R21 | Hồng Mông | 8 | 923,921 | 125,001 | 48,913 | 130,436 | 303 | 4.95% | — |  |
| Hồng Mông Giới | R21 | Hồng Mông | 9 | 959,116 | 129,763 | 50,777 | 135,405 | 305 | 5.14% | +40.0% → R22 t1 | Viên Mãn → đột phá |
| Hồng Mông Giới | R22 | Thái Sơ | 1 | 995,652 | 134,706 | 52,711 | 140,563 | 306 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R21) |
| Hồng Mông Giới | R22 | Thái Sơ | 2 | 1,033,580 | 139,837 | 54,719 | 145,917 | 308 | 3.95% | — |  |
| Hồng Mông Giới | R22 | Thái Sơ | 3 | 1,072,953 | 145,164 | 56,803 | 151,476 | 310 | 4.11% | — |  |
| Hồng Mông Giới | R22 | Thái Sơ | 4 | 1,113,825 | 150,694 | 58,967 | 157,246 | 311 | 4.26% | — |  |
| Hồng Mông Giới | R22 | Thái Sơ | 5 | 1,156,255 | 156,434 | 61,213 | 163,236 | 313 | 4.42% | — |  |
| Hồng Mông Giới | R22 | Thái Sơ | 6 | 1,200,300 | 162,394 | 63,545 | 169,454 | 315 | 4.59% | — |  |
| Hồng Mông Giới | R22 | Thái Sơ | 7 | 1,246,024 | 168,580 | 65,966 | 175,909 | 317 | 4.77% | — |  |
| Hồng Mông Giới | R22 | Thái Sơ | 8 | 1,293,489 | 175,001 | 68,479 | 182,610 | 318 | 4.95% | — |  |
| Hồng Mông Giới | R22 | Thái Sơ | 9 | 1,342,763 | 181,668 | 71,087 | 189,566 | 320 | 5.14% | +40.0% → R23 t1 | Viên Mãn → đột phá |
| Hồng Mông Giới | R23 | Thái Cực | 1 | 1,393,913 | 188,588 | 73,795 | 196,788 | 322 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R22) |
| Hồng Mông Giới | R23 | Thái Cực | 2 | 1,447,012 | 195,772 | 76,607 | 204,284 | 324 | 3.95% | — |  |
| Hồng Mông Giới | R23 | Thái Cực | 3 | 1,502,134 | 203,230 | 79,525 | 212,066 | 325 | 4.11% | — |  |
| Hồng Mông Giới | R23 | Thái Cực | 4 | 1,559,355 | 210,972 | 82,554 | 220,144 | 327 | 4.26% | — |  |
| Hồng Mông Giới | R23 | Thái Cực | 5 | 1,618,756 | 219,008 | 85,699 | 228,530 | 329 | 4.42% | — |  |
| Hồng Mông Giới | R23 | Thái Cực | 6 | 1,680,420 | 227,351 | 88,963 | 237,236 | 331 | 4.59% | — |  |
| Hồng Mông Giới | R23 | Thái Cực | 7 | 1,744,433 | 236,012 | 92,352 | 246,273 | 332 | 4.77% | — |  |
| Hồng Mông Giới | R23 | Thái Cực | 8 | 1,810,885 | 245,002 | 95,870 | 255,654 | 334 | 4.95% | — |  |
| Hồng Mông Giới | R23 | Thái Cực | 9 | 1,879,868 | 254,335 | 99,522 | 265,393 | 336 | 5.14% | +40.0% → R24 t1 | Viên Mãn → đột phá |
| Hồng Mông Giới | R24 | Vô Cực | 1 | 1,951,478 | 264,024 | 103,314 | 275,503 | 338 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R23) |
| Hồng Mông Giới | R24 | Vô Cực | 2 | 2,025,817 | 274,081 | 107,249 | 285,998 | 340 | 3.95% | — |  |
| Hồng Mông Giới | R24 | Vô Cực | 3 | 2,102,987 | 284,522 | 111,335 | 296,892 | 342 | 4.11% | — |  |
| Hồng Mông Giới | R24 | Vô Cực | 4 | 2,183,097 | 295,360 | 115,576 | 308,202 | 343 | 4.26% | — |  |
| Hồng Mông Giới | R24 | Vô Cực | 5 | 2,266,259 | 306,612 | 119,978 | 319,942 | 345 | 4.42% | — |  |
| Hồng Mông Giới | R24 | Vô Cực | 6 | 2,352,589 | 318,291 | 124,549 | 332,130 | 347 | 4.59% | — |  |
| Hồng Mông Giới | R24 | Vô Cực | 7 | 2,442,207 | 330,416 | 129,293 | 344,782 | 349 | 4.77% | — |  |
| Hồng Mông Giới | R24 | Vô Cực | 8 | 2,535,239 | 343,003 | 134,219 | 357,916 | 351 | 4.95% | — |  |
| Hồng Mông Giới | R24 | Vô Cực | 9 | 2,631,815 | 356,069 | 139,331 | 371,550 | 353 | 5.14% | +40.0% → R25 t1 | Viên Mãn → đột phá |
| Bản Nguyên Giới | R25 | Bản Nguyên | 1 | 2,732,070 | 369,633 | 144,639 | 385,704 | 355 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R24) |
| Bản Nguyên Giới | R25 | Bản Nguyên | 2 | 2,836,144 | 383,714 | 150,149 | 400,397 | 357 | 3.95% | — |  |
| Bản Nguyên Giới | R25 | Bản Nguyên | 3 | 2,944,182 | 398,331 | 155,868 | 415,649 | 359 | 4.11% | — |  |
| Bản Nguyên Giới | R25 | Bản Nguyên | 4 | 3,056,336 | 413,504 | 161,806 | 431,483 | 361 | 4.26% | — |  |
| Bản Nguyên Giới | R25 | Bản Nguyên | 5 | 3,172,763 | 429,256 | 167,970 | 447,919 | 363 | 4.42% | — |  |
| Bản Nguyên Giới | R25 | Bản Nguyên | 6 | 3,293,624 | 445,608 | 174,368 | 464,982 | 365 | 4.59% | — |  |
| Bản Nguyên Giới | R25 | Bản Nguyên | 7 | 3,419,090 | 462,583 | 181,011 | 482,695 | 366 | 4.77% | — |  |
| Bản Nguyên Giới | R25 | Bản Nguyên | 8 | 3,549,334 | 480,204 | 187,906 | 501,083 | 368 | 4.95% | — |  |
| Bản Nguyên Giới | R25 | Bản Nguyên | 9 | 3,684,541 | 498,497 | 195,064 | 520,170 | 370 | 5.14% | +40.0% → R26 t1 | Viên Mãn → đột phá |
| Bản Nguyên Giới | R26 | Quy Nhất | 1 | 3,824,898 | 517,486 | 202,495 | 539,986 | 372 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R25) |
| Bản Nguyên Giới | R26 | Quy Nhất | 2 | 3,970,601 | 537,199 | 210,208 | 560,555 | 375 | 3.95% | — |  |
| Bản Nguyên Giới | R26 | Quy Nhất | 3 | 4,121,855 | 557,663 | 218,216 | 581,909 | 377 | 4.11% | — |  |
| Bản Nguyên Giới | R26 | Quy Nhất | 4 | 4,278,871 | 578,906 | 226,528 | 604,076 | 379 | 4.26% | — |  |
| Bản Nguyên Giới | R26 | Quy Nhất | 5 | 4,441,868 | 600,959 | 235,158 | 627,087 | 381 | 4.42% | — |  |
| Bản Nguyên Giới | R26 | Quy Nhất | 6 | 4,611,074 | 623,851 | 244,116 | 650,975 | 383 | 4.59% | — |  |
| Bản Nguyên Giới | R26 | Quy Nhất | 7 | 4,786,725 | 647,616 | 253,415 | 675,773 | 385 | 4.77% | — |  |
| Bản Nguyên Giới | R26 | Quy Nhất | 8 | 4,969,068 | 672,286 | 263,068 | 701,516 | 387 | 4.95% | — |  |
| Bản Nguyên Giới | R26 | Quy Nhất | 9 | 5,158,357 | 697,895 | 273,089 | 728,239 | 389 | 5.14% | +40.0% → R27 t1 | Viên Mãn → đột phá |
| Bản Nguyên Giới | R27 | Nguyên Thủy | 1 | 5,354,857 | 724,481 | 283,492 | 755,980 | 391 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R26) |
| Bản Nguyên Giới | R27 | Nguyên Thủy | 2 | 5,558,842 | 752,079 | 294,292 | 784,778 | 393 | 3.95% | — |  |
| Bản Nguyên Giới | R27 | Nguyên Thủy | 3 | 5,770,597 | 780,728 | 305,502 | 814,673 | 395 | 4.11% | — |  |
| Bản Nguyên Giới | R27 | Nguyên Thủy | 4 | 5,990,419 | 810,468 | 317,140 | 845,706 | 398 | 4.26% | — |  |
| Bản Nguyên Giới | R27 | Nguyên Thủy | 5 | 6,218,615 | 841,342 | 329,221 | 877,922 | 400 | 4.42% | — |  |
| Bản Nguyên Giới | R27 | Nguyên Thủy | 6 | 6,455,503 | 873,392 | 341,762 | 911,365 | 402 | 4.59% | — |  |
| Bản Nguyên Giới | R27 | Nguyên Thủy | 7 | 6,701,415 | 906,662 | 354,781 | 946,082 | 404 | 4.77% | — |  |
| Bản Nguyên Giới | R27 | Nguyên Thủy | 8 | 6,956,695 | 941,200 | 368,296 | 982,122 | 406 | 4.95% | — |  |
| Bản Nguyên Giới | R27 | Nguyên Thủy | 9 | 7,221,700 | 977,054 | 382,325 | 1,019,534 | 408 | 5.14% | +40.0% → R28 t1 | Viên Mãn → đột phá |
| Bản Nguyên Giới | R28 | Đạo Tôn | 1 | 7,496,799 | 1,014,273 | 396,889 | 1,058,372 | 411 | 3.81% ⟵ tầng mở đầu | — | tầng mở đầu cảnh giới (cú nhảy VÀO đây = Breakthrough Bonus của R27) |
| Bản Nguyên Giới | R28 | Đạo Tôn | 2 | 7,782,378 | 1,052,910 | 412,008 | 1,098,689 | 413 | 3.95% | — |  |
| Bản Nguyên Giới | R28 | Đạo Tôn | 3 | 8,078,836 | 1,093,019 | 427,703 | 1,140,542 | 415 | 4.11% | — |  |
| Bản Nguyên Giới | R28 | Đạo Tôn | 4 | 8,386,587 | 1,134,656 | 443,996 | 1,183,989 | 417 | 4.26% | — |  |
| Bản Nguyên Giới | R28 | Đạo Tôn | 5 | 8,706,061 | 1,177,879 | 460,909 | 1,229,091 | 420 | 4.42% | — |  |
| Bản Nguyên Giới | R28 | Đạo Tôn | 6 | 9,037,704 | 1,222,748 | 478,467 | 1,275,911 | 422 | 4.59% | — |  |
| Bản Nguyên Giới | R28 | Đạo Tôn | 7 | 9,381,982 | 1,269,327 | 496,693 | 1,324,515 | 424 | 4.77% | — |  |
| Bản Nguyên Giới | R28 | Đạo Tôn | 8 | 9,739,374 | 1,317,680 | 515,614 | 1,374,970 | 427 | 4.95% | — |  |
| Bản Nguyên Giới | R28 | Đạo Tôn | 9 | 10,110,380 | 1,367,875 | 535,255 | 1,427,348 | 429 | 5.14% | — (mốc cao nhất đã đặt tên; R29+ mở theo update) | Viên Mãn (đỉnh nội dung hiện có) |


## Ghi chú đọc bảng
- Giá trị tại (R,t) = base × Γ^((R−1)+(t−1)/9). Kiểm tra: R8 t9 ATK = 115×1.40^7.889 ≈ 1,635 ✓.
- Cột **cₜ** lặp cùng bộ 9 giá trị ở MỌI đại cảnh giới (3.81%→5.14%), Σ = **+40%** = cột Breakthrough Bonus ở t9.
- **Tầng sâu (t>9):** cộng thêm `Max(e)=120%×(e/27)^0.8` (biên trên, điểm rơi do Cơ Duyên) — xem
  `character-stats.md §5.5` + `damage-formula.md §7`. Bảng này chỉ case chuẩn (đột phá tại t9).

## Thuộc tính NHÂN VẬT: Thể Chất & Thiên Phú (bảng phụ) — MỚI 2026-11-30

> **⚠️ MỌI SỐ ILLUSTRATIVE — cần playtest.** Founder yêu cầu thêm 2 cột
> *"Hệ số tăng trưởng thể chất đặc biệt"* và *"Hệ số Tăng trưởng Thiên phú"*.

### Cấu trúc dữ liệu (✅ ĐÃ CHỐT 2026-11-30 — founder xác nhận)
Bảng founder paste ban đầu đặt 2 cột này **NGANG HÀNG với cột R** (mỗi R một
giá trị cố định), nhưng founder đã xác nhận: **Thể Chất** và **Thiên Phú** là
thuộc tính đặc thù của **NHÂN VẬT** — roll/khai mở MỘT LẦN lúc tạo nhân vật
(hoặc khi khai linh R0), **không đổi theo cảnh giới R**. Hai người CÙNG R10 có thể khác
thể chất/thiên phú; một người R10 Thiên Phú Địa không "tự thành" Thiên Phú khác
khi lên R11. Vì vậy:
- **Chúng KHÔNG phải cột theo R.** Trong bảng chính R0→R28 ở trên, 2 "cột" này
  là **hằng số = 1.0** cho mọi dòng (bảng chính = **Phàm Thể ×1.0 × Thiên Phú
  Hoàng ×1.0** = baseline). Đây đúng với dòng R0 founder tự điền (cả hai = 1).
  Tôi **không** nhân đôi ~250 dòng bằng một cột toàn `1.0` (noise); thay vào đó
  định nghĩa biến thiên ở **bảng phụ** dưới đây — áp bằng công thức ghép nối.
- **Mâu thuẫn ý nghĩa "tăng trưởng":** founder gọi đây là *"Hệ số **tăng
  trưởng**"*. Nếu nghĩa là **tốc độ tu luyện** (exp/thời gian để lên cảnh giới
  → thiên phú cao lên nhanh hơn), thì đó là domain của
  `cultivation-progression-designer`, **KHÔNG phải combat**: ở một (R,t) cố
  định hai người sẽ có stat combat Y HỆT, thiên phú chỉ quyết định AI ĐẾN (R,t)
  đó TRƯỚC. Combat chỉ cần biết nhân vật đang ở đâu trên đường cong.
  Phần dưới đây định nghĩa **tác động combat trực tiếp ở CÙNG cảnh giới** (một
  tilt nhỏ có chặn trần) — tách bạch với tốc-độ-tu-luyện.

### Vì sao KHÔNG nhân thẳng raw vào stat (đã kiểm chứng số)
Nhân thẳng `Stat × TalentRaw` phá vỡ hierarchy `Γ=1.40` ngay lập tức:

| Thiên phú | raw | Nhân thẳng = +? đại cảnh giới worth of stat |
|---|---|---|
| Hoàng | 1 | +0.00 |
| Địa | 4 | **+4.12** (≈ hơn địch 4 đại cảnh giới!) |
| Đạo | 512 | **+18.54** (hoàn toàn vô nghĩa) |

→ Một thiên tài Đạo cấp R1 sẽ nghiền nát Đạo Tôn R28. **Loại bỏ nhân thẳng.**
Dùng **mapping nén log2 có chặn trần** để thiên phú/thể chất là *gia vị chiến
thuật* (tối đa ~1 đại cảnh giới ở cực hạn huyền thoại), không phải nút tắt
cảnh giới.

### Thang giá trị 2 trục → file riêng
Để founder tự bổ sung loại/cấp mà không đụng bảng stat chính, thang raw +
hệ số được tách ra:
- **Thang Thể Chất** (raw, `PhysMult`, cách thêm loại) → **`physique-table.md`**.
- **Thang Thiên Phú** (11 cấp + Vô Hạn + công thức tường minh + bảng kiểm tra
  không bùng nổ, `TalMult`) → **`talent-table.md`**.

Tóm tắt công thức (chi tiết + mọi giá trị raw ở 2 file trên):
`PhysMult = 1 + 0.06 × log₂(raw)` · `TalMult = 1 + 0.027 × min(log₂(raw), 10)`.
Nhân thẳng raw bị bác bỏ (Đạo cấp nhân thẳng = +18.5 đại cảnh giới, phá
hierarchy `Γ=1.40`) — dùng mapping nén log2 có chặn trần.

### Công thức ghép nối vào stat combat
```
Stat_final(R,t) = Stat_table(R,t) × PhysMult × TalMult
```
- `Stat_table(R,t)` = số HP/ATK/DEF/MP trong bảng chính (= baseline Phàm×Hoàng).
- Nhân vào **ATK, HP, DEF, MP** (SPD/ACC/DODGE giữ nguyên — không để thiên phú
  bẻ cả thứ-tự-lượt lẫn né tránh; chúng đã scale chậm `Γ=1.05` theo thiết kế).
- Áp **1 lần lên stat**, trước khi vào công thức `damage-formula.md §2`. KHÔNG
  nhân vào `SkillCoef` (tránh nhân chồng).

### Kiểm chứng balance (script, `/c/Python314/python`)
- **@R10: A = Linh Thể + Thiên Phú Địa vs B = Phàm Thể + Hoàng:** A = ×1.154
  (+15.4% stat) = **0.43 đại cảnh giới**. A mạnh hơn rõ ở trận cùng cảnh giới
  nhưng **không thắng được người hơn hẳn 1 đại cảnh giới** (`Γ=1.40` ⇒ +40%).
  Hợp lý: tài năng là lợi thế, không thay thế cảnh giới.
- **Cực hạn Tiên Thiên Linh Thể + Đạo cấp:** ×1.416 (+41.6%) = **1.03 đại cảnh
  giới** — trần huyền thoại: thiên tài bẩm sinh đánh ngang ~1 bậc đại cảnh giới
  trên ở cùng mốc. Đây là **CEILING cố ý**, chỉ đạt ở tổ hợp hiếm nhất.
- **Rủi ro/outlier:** nếu founder sau này thêm thể chất raw ≫5 (ở
  `physique-table.md`) hoặc thiên phú >Đạo ngoài Vô Hạn (ở `talent-table.md`),
  phải re-check trần tổ hợp Phys×Tal **không vượt ×1.40** (1 đại cảnh giới) —
  nếu vượt sẽ bắt đầu lật được chênh 1 bậc, phá hierarchy. (Ràng buộc này đã
  ghi lại trong mục "Cách thêm" của cả 2 file.)

### Giả định cần verify (founder xác nhận)
1. **Thể Chất & Thiên Phú — ✅ ĐÃ CHỐT 2026-11-30:** founder xác nhận đây là
   thuộc tính đặc thù của NHÂN VẬT, roll một lần, KHÔNG đổi theo cảnh giới R.
   Không còn câu hỏi mở.
2. **`β_phys=0.06`, `β_tal=0.027`, trần `log₂≤10`** — illustrative, chọn để
   trần tổ hợp ≈ 1 đại cảnh giới. Founder có thể muốn tilt mạnh/yếu hơn →
   chỉnh β, miễn giữ trần tổ hợp < ×1.40.
3. **R0 baseline — ✅ ĐÃ CHỐT 2026-11-30:** founder chốt R0 = HP100/ATK10/DEF10/MP50
   (bộ founder tự ghi), bỏ baseline PL cũ. R0 nay là mốc tutorial độc lập,
   không liền mạch `Γ^PL` vào R1 (xem mục "Baseline Phàm Giới (R0)" ở đầu file).
   Không còn câu hỏi mở.

## Ngoài phạm vi
- Baseline R0 = 100/10/10/50 (founder chốt 2026-11-30). Đường cong exp/tốc độ tu
  luyện R0→R1 vẫn thuộc `cultivation-progression-designer`.
- **"Tốc độ tăng trưởng/tu luyện" theo Thể Chất/Thiên Phú** (thiên phú cao →
  lên cảnh giới nhanh hơn, raw Vô Hạn tăng vô hạn) → **domain
  `cultivation-progression-designer`** (exp/thời-gian). Tôi chỉ định nghĩa
  *tác động combat ở cảnh giới cố định*, không định tốc độ lên cấp.
- Cơ chế **roll/khai mở** thể chất/thiên phú (tỉ lệ ra mỗi cấp, reroll bằng
  tài nguyên) → `game-economy-designer`.
- Trang bị/Cơ Duyên/tài nguyên → `game-economy-designer`. Tên hiển thị →
  `xianxia-narrative-writer`.

## Changelog
- **2026-11-30 (bản 4)** — Founder chốt **câu #1**: Thể Chất & Thiên Phú là
  thuộc tính đặc thù của NHÂN VẬT (roll 1 lần, không đổi theo R). Đổi mục "Mâu
  thuẫn cấu trúc dữ liệu" + giả định #1 từ câu hỏi mở → khẳng định. Chỉ còn #2
  (β/trần tổ hợp) là giả định mở.
- **2026-11-30 (bản 3)** — Founder chốt **R0 = 100/10/10/50 (bộ founder tự
  ghi)**, bỏ baseline PL cũ (Phàm Thể 434/59/23/61, Khai Linh 607/82/32/86).
  Gộp 2 dòng R0 → 1 dòng Khai Linh. R0 nay là **mốc tutorial độc lập, KHÔNG
  liền mạch `Γ^PL` vào R1** (nhảy R0→R1t1 ≈ ×8.5 HP / ×11.5 ATK — lớn nhưng hợp
  lý cho đột phá đầu game). SPD R0=96 do combat chọn (≈87% R1t1). Câu hỏi R0
  (#3) đã chốt, gỡ khỏi mục giả định mở.
- **2026-11-30 (bản 2)** — Tách **Bảng Thể Chất → `physique-table.md`** và
  **Bảng Thiên Phú → `talent-table.md`** ra file riêng theo yêu cầu founder, để
  founder tự mở rộng loại/cấp mà không phải đụng bảng stat chính. File chính
  giữ lại phần **ghép nối `Stat_final = Stat_table × PhysMult × TalMult` +
  kiểm chứng balance + giả định** (nơi 2 trục gặp bảng stat), chỉ thay 2 bảng
  thang bằng dòng tham chiếu. KHÔNG đổi số liệu nào đã chốt.
- **2026-11-30** — Founder yêu cầu "hoàn thiện bảng" (thêm 2 cột Thể Chất &
  Thiên Phú). **Quyết định mấu chốt:** 2 trục này là **thuộc tính nhân vật
  (roll 1 lần), không phải thuộc tính cảnh giới** — bảng founder paste chúng
  thành cột-theo-R là nhầm cấu trúc. Bảng chính R0→R28 giữ nguyên số (= baseline
  Phàm×Hoàng, 2 "cột" hằng =1.0). Thêm **bảng phụ A/B + công thức Vô Hạn tường
  minh + công thức ghép nối `Stat×PhysMult×TalMult`**. Dùng **mapping nén log2
  có chặn trần** (bác nhân thẳng vì Đạo cấp nhân thẳng = +18.5 đại cảnh giới,
  phá hierarchy `Γ=1.40`). Verify script: tổ hợp cực hạn ≈ 1 đại cảnh giới
  (CEILING cố ý); Vô Hạn combat tiệm cận Đạo +2.7% (ưu thế thật ở tiến độ, thuộc
  progression). Mọi số illustrative, cần playtest.
