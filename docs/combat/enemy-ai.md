# Combat — AI & Hành vi Địch (Thí luyện Path LUYỆN KHÍ)

> Chủ sở hữu: `combat-designer`. Neo GDD + lore (quái/boss theo mạch tu tiên của `lore/`).
> **⚠️ ILLUSTRATIVE — cần playtest.** Stat địch dùng `Stat = base × Γ^PL_người_chơi × τ` (damage-formula §5).
> Chỉ path **Luyện Khí** round này.

---

## Phân loại địch (theo độ phức tạp hành vi)

| Loại | `τ` (ngân sách stat) | AI | Vai trò |
|---|---|---|---|
| **Quái thường** (yêu thú, tán tu) | 0.80–0.96 | rule đơn giản | farm / thí luyện cốt truyện |
| **Tinh anh** (ma tu, thú vương) | 1.05–1.12 | rule + 1 cơ chế đặc trưng | thử thách tuỳ chọn |
| **Boss Giới** (đại yêu/ma đầu/thủ hộ) | 1.10–1.25 | **nhiều pha** | cao trào mỗi Giới |

> Mạch lore: địch Tu Chân Giới = yêu thú/tán tu thấp; Linh Giới = ma tu/linh thú ngàn năm; Tiên/Thần
> Giới = tiên vệ/thần binh; Hỗn Độn+ = sinh vật hỗn mang. Tên/flavor cụ thể do narrative; combat chỉ
> định *hành vi + ngân sách stat*.

---

## 1. Quái thường — cây quyết định (ưu tiên tuần tự)

```
MỖI LƯỢT:
  1. NẾU skill mạnh (nuke) sẵn sàng VÀ đủ MP:
        → dùng nuke lên mục tiêu theo TARGET_RULE
  2. NGƯỢC LẠI → đánh thường lên mục tiêu theo TARGET_RULE

TARGET_RULE (quái thường, chọn 1 theo loại — KHÔNG tối ưu quá, giữ "ngốc" hợp lý):
  - "hung hãn":   mục tiêu HP% thấp nhất        (gây áp lực kết liễu)
  - "bản năng":   mục tiêu ngẫu nhiên có trọng số theo "threat"
  - "ngây":       mục tiêu đầu hàng (đơn giản nhất)
```

- **Random có kiểm soát:** chọn skill/mục tiêu kèm ~10–15% nhiễu ngẫu nhiên để không "bắt bài" 100%,
  nhưng KHÔNG random hoàn toàn (tránh cảm giác vô lý). Quái thường **không** dùng shield/hồi phục.

---

## 2. Tinh anh — rule + 1 cơ chế đặc trưng

Như quái thường, cộng **đúng 1** cơ chế tạo điểm nhấn (chọn theo flavor), để người chơi phải phản ứng:
- *Linh Thuẫn:* mỗi 3 lượt tự shield 25% HP → buộc người chơi dồn burst đúng cửa sổ.
- *Khắc hệ:* mang hệ khắc 1 skill chủ lực giả định của người chơi → thưởng cho việc đổi hệ/đội hình.
- *Cuồng Bạo:* khi HP < 40%, +25% ATK → trừng phạt việc "rề rà" không kết liễu.

---

## 3. Boss — thiết kế theo PHA (phase)

Boss có **≥2 pha**, chuyển pha theo **% HP** (rõ ràng, người chơi đọc được). Khung 3-pha mẫu:

| Pha | Ngưỡng HP | Hành vi | Mục đích nhịp |
|---|---|---|---|
| **Pha 1** | 100 – 60 % | Pattern cơ bản: luân phiên nuke đơn + đánh thường; mỗi 3 lượt 1 AoE nhẹ | dạy pattern, "khởi động" |
| **Pha 2** | 60 – 30 % | Mở skill nguy hiểm: AoE mạnh (coef 2.5) mỗi 2 lượt + **tự buff +20% ATK 1 lần** khi vào pha | tăng áp lực, cần shield/né |
| **Pha 3 (cuồng)** | < 30 % | Rút ngắn CD ult (CD 5→3), ưu tiên ult liên tục; thêm debuff câm skill người chơi 1 lượt | cao trào "được ăn cả" — đua DPS |

### Cây quyết định boss (trong 1 pha)
```
MỖI LƯỢT:
  1. NẾU vừa chuyển sang pha mới VÀ có skill "vào-pha" (buff/triệu hồi) → dùng NGAY (telegraph 1 lượt).
  2. NẾU ult sẵn sàng VÀ đủ MP VÀ (đang pha ≥2) → ult.
  3. NẾU AoE sẵn sàng VÀ ≥2 mục tiêu người chơi còn sống → AoE.
  4. NẾU HP < 30% (pha cuồng) VÀ có debuff → ưu tiên debuff lên mục tiêu DPS cao nhất (ít DEF nhất).
  5. NGƯỢC LẠI → nuke lên mục tiêu DEF thấp nhất (mô phỏng "nhắm chỗ yếu").
```

- **Telegraph:** skill nguy hiểm (AoE mạnh/ult) báo trước 1 lượt (hiển thị "đang tụ lực") → người chơi
  có cửa sổ phản ứng (shield/né). Chống cảm giác "bất công", vẫn giữ áp lực.
- **Điều kiện chuyển pha** theo % HP là chính; có thể thêm "hoặc sau N lượt" để tránh kẹt khi người chơi
  thiếu burst (anti-softlock).

### Ngũ hành boss
Boss mang 1 hệ rõ (theo lore Giới) → thưởng người chơi chuẩn bị hệ khắc (+10% dmg, damage-formula §6).
KHÔNG cho boss hệ khắc *toàn bộ* kit người chơi (tránh "phải có đúng 1 hệ mới thắng" = cứng nhắc).

---

## 4. Nguyên tắc chung AI (tránh 2 thái cực)
- **Không bắt bài quá dễ:** luôn có nhiễu ngẫu nhiên ~10–15% trong chọn skill/mục tiêu.
- **Không ngẫu nhiên vô lý:** mọi lựa chọn nằm trong rule ưu tiên rõ ràng; không "random thuần" gây ức chế.
- **AI không hồi phục vô hạn:** nếu boss có heal, giới hạn số lần / có cooldown dài, để trận luôn hội tụ
  (không kéo dài vô định).
- **PvP giả lập (nếu dùng AI mô phỏng người chơi):** AI ưu tiên dùng skill mạnh khi có lợi thế, shield/
  rút khi HP<35%, mang ngũ hành hợp lý — để trận không đoán trước 100%. (Chưa cần ở round PvE-only; ghi
  sẵn khung.)

---

## 5. Kiểm chứng (liên kết balance-sheet.md)
- Rule boss + telegraph đã phản ánh trong mô phỏng (shield khi HP<35%, ưu tiên ult/nuke). Sim xác nhận
  trận "cân sức" ~8.8 round, boss `τ≥1.2` đẩy win-rate người chơi xuống vùng cần chiến thuật (xem
  `balance-sheet.md §τ`). Chi tiết pha boss (coef, CD pha 3) cần playtest tinh chỉnh cảm giác.

## Ngoài phạm vi
- Tên/flavor/lore từng quái-boss → `xianxia-narrative-writer`.
- Giá trị thưởng khi hạ boss → `game-economy-designer`.
- AI cho Dị Nhân/multi-path → chưa thiết kế (Roadmap).
