# One-Pager — Tầm nhìn dự án (Vision)

> Chủ sở hữu tài liệu: founder (chưa gán agent cụ thể — tài liệu neo tầm nhìn, không thuộc
> domain gameplay nào trong 4 agent hiện có).
> Phạm vi: trả lời "game này là gì, cho ai, khác gì trên thị trường" ở mức 1 trang — là điểm
> neo cho mọi quyết định progression/combat/economy/lore về sau, KHÔNG tự quyết số liệu
> gameplay (số đó vẫn thuộc đúng agent domain).
>
> **Trạng thái:** bản đầu, tổng hợp lại từ các quyết định founder đã chốt rải rác trong
> `docs/progression/`, `docs/economy/`, `lore/` (xem Nguồn). Working title là placeholder.

---

## 1. Working Title

**[CHƯA CHỐT — placeholder: "Vong Giới Lục" / "Nghịch Thiên Ký"]** — founder tự chọn tên chính
thức sau; không ảnh hưởng thiết kế, chỉ dùng để gọi dự án trong tài liệu.

## 2. High Concept (1 câu)

> Idle cultivation RPG trên mobile, nơi người chơi tu luyện xuyên **4 lộ trình song song**
> (Luyện Khí / Luyện Thể / Ma Pháp / Dị Nhân) pha trộn **xianxia Đông phương + huyền ảo
> phương Tây**, leo qua **8 tầng thế giới (Giới)** bằng world-gating — không prestige, không
> rớt cảnh giới khi thất bại.

## 3. Genre & Platform

| Mục | Giá trị | Trạng thái |
|---|---|---|
| Genre | Idle/incremental cultivation + Turn-based RPG combat | Chốt |
| Platform | Mobile-first | Chốt (ASSUMP-6, `docs/economy/resources.md`) — PC/web sau là câu hỏi mở |
| Thị trường chính | Việt Nam | Chốt (định giá IAP theo VNĐ — chờ founder chốt số) |
| Business model | F2P + IAP/VIP | Hướng đã chốt; **gacha/giá IAP cụ thể CHƯA chốt** — blocker đang chờ founder |

## 4. Target Audience

- **Người chơi casual, phiên chơi ngắn:** ~20–30 phút/ngày (session chủ động: thu hoạch exp
  offline, đột phá, 1 trận thí luyện) — phần lớn giá trị tích luỹ qua **idle offline**, không
  cần cắm màn hình liên tục.
- **Người quen thể loại tu tiên/idle RPG mobile** (ví dụ các game tu tiên nhàn rỗi VN/TQ phổ
  biến) nhưng muốn **chiều sâu bản sắc 4 lộ trình** thay vì 1 ladder đơn.
- **F2P nhạy cảm với pay-to-win** — xem mục 6 (nguyên tắc công bằng là một USP, không chỉ ràng
  buộc đạo đức).

## 5. Ba Pillar cốt lõi

1. **Idle công bằng, active có cảm xúc.** Tầng idle lo "chờ" (exp/tài nguyên tự sinh
   online+offline); mọi khoảnh khắc chủ động (thu hoạch, đột phá, thí luyện, phi thăng) đều
   phải tạo cao trào thật — không có lượt mở app nào "vô vị". *(Nguồn:
   `docs/progression/core-loop-and-realms.md` §Tổng quan Gameplay Loop)*
2. **Đa lộ trình, một thế giới.** 4 path tu luyện độc lập (ladder/exp curve riêng từng path)
   nhưng dùng CHUNG khung 8 Giới/world-gating — bản sắc sâu mà không nhân bản chi phí thiết kế
   thế giới 4 lần. *(Nguồn: cùng file, §Đa Lộ Trình Tu Luyện — "Model B")*
3. **Anti-rage-quit, risk có trần.** Thất bại đột phá (tẩu hoả) hoặc canh bạc tầng sâu (Nghịch
   Thiên) luôn gây đau nhưng **không bao giờ rớt cảnh giới/Giới** — rủi ro là lựa chọn opt-in,
   không phải cái giá ép buộc để tiến bộ. *(Nguồn: cùng file, §Điều kiện & nghi thức đột phá)*

## 6. USP — khác gì trên thị trường

- **4 lộ trình tu luyện song song trên 1 nhân vật** (không phải chọn class 1 lần rồi thôi) —
  hiếm thấy ở game tu tiên idle mobile VN hiện tại, thường chỉ có 1 ladder chính.
- **World-gating thay prestige:** không reset tiến độ để "cảm giác mới" — thay vào đó leo 8
  Giới, mỗi Giới là nội dung/kiểu chơi mới thật. Giảm friction "mất hết làm lại" vốn gây ức chế
  ở game tu tiên có prestige truyền thống.
- **Cam kết công bằng F2P rõ ràng** (cơ chế, không phải marketing suông): tài nguyên đột phá
  (ĐP) luôn farm được, EXP luôn là wall đến sau ĐP → F2P không bao giờ bị tiền tệ cứng chặn
  đường; P2W chỉ mua "bớt chờ", có trần tương đối. *(Nguồn: `docs/economy/resources.md`
  §Idle/F2P safeguard)*

## 7. Core Loop (tóm tắt 1 dòng)

```
Tu luyện (idle) → Đột phá (tiểu/đại cảnh giới, có rủi ro ở mốc lớn) → Thí luyện (combat chủ động)
→ Thưởng → [đủ mốc Giới] → Phi thăng → Giới mới (map/nội dung/path mới) → lặp lại
```
Chi tiết đầy đủ: `docs/progression/core-loop-and-realms.md`.

## 8. Phạm vi & ràng buộc (vì là dự án solo/startup)

- Build **tuần tự theo path**: Luyện Khí trước (test core loop đầy đủ 8 Giới), 3 path còn lại
  (Luyện Thể/Ma Pháp/Dị Nhân) sau khi core loop chứng minh được.
- Giai đoạn hiện tại là **thiết kế (GDD/lore), chưa chọn stack kỹ thuật** — One-pager này không
  giả định engine/công nghệ.
- Chưa có Art Bible/Audio direction — hợp lý ở giai đoạn chưa có artist; bổ sung khi cần.

## 9. Open Questions (blocker cần founder)

- **Business model cụ thể:** gacha rate, bậc giá IAP/VIP theo VNĐ — đang chặn
  `game-economy-designer` hoàn thiện economy đầy đủ.
- **Platform ngoài mobile** (PC/web) — có cần sớm hay để sau launch?
- **Working title chính thức** — cần chốt trước khi làm Art Bible/marketing asset.

## Nguồn (tổng hợp từ)

- `docs/progression/core-loop-and-realms.md` (core loop, pillar 1–3, path/world-gating)
- `docs/economy/resources.md` (platform/market, F2P safeguard — USP mục 6)
- `lore/00-world-bible.md` (thế giới quan nền, xianxia + phương Tây)

## Changelog
- 2026-12-04: Khởi tạo one-pager, tổng hợp lại từ quyết định founder đã chốt rải rác trong
  progression/economy/lore (chưa có nội dung MỚI — đây là bản "neo" lại tầm nhìn đã tồn tại
  ngầm, chưa từng viết thành 1 trang riêng). Working title và business model cụ thể còn mở.
