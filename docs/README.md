# Game Design Documentation — Index

> Đây là **GDD tổng** (Game Design Document) của project, tổ chức theo mô hình
> "docs-as-code": mỗi domain gameplay là 1 folder riêng, sở hữu bởi 1 sub-agent
> cụ thể (xem `.claude/agents/`). File này chỉ là **mục lục** — nội dung thật
> nằm trong từng folder con. Khi thêm tài liệu mới, **đọc trước**
> `../CLAUDE.md` mục 9 (quy ước đặt tên/vị trí file).

## Cấu trúc & chủ sở hữu

| Domain | Folder | Chủ sở hữu (agent) | Tình trạng |
|---|---|---|---|
| **Vision** — tầm nhìn 1 trang, pillar, USP, target audience | [`vision/`](vision/) | founder (chưa gán agent) | Mới mở — 1 one-pager, working title & business model còn mở |
| **Progression** — core loop, hệ thống cảnh giới, công thức tăng trưởng | [`progression/`](progression/) | `cultivation-progression-designer` | 1 file sâu, chỉ path Luyện Khí; 3 path phụ (Luyện Thể/Ma Pháp/Dị Nhân) chưa thiết kế |
| **Combat** — skill, công thức sát thương, AI, bảng chỉ số, balance | [`combat/`](combat/) | `combat-designer` | Đầy nhất — có script mô phỏng TTK; chỉ path Luyện Khí |
| **Economy** — tài nguyên, gacha, IAP/VIP, retention kinh tế | [`economy/`](economy/) | `game-economy-designer` | Mới khởi động — chỉ có tài nguyên đột phá cơ bản; gacha/IAP/VIP chờ founder chốt mô hình kinh doanh |
| **Narrative/Lore** — thế giới quan, tên gọi, cốt truyện, quest | [`../lore/`](../lore/) | `xianxia-narrative-writer` | 2/6+ file theo convention (`00`–`05`); có 1 quest mẫu (`lore/quests/`) |
| **Content Design** — màn/dungeon/thí luyện cụ thể | [`content/`](content/) | `combat-designer` | Mới mở — 1 khu Thí Luyện mẫu cho R1 Luyện Khí |
| **UX/UI** — wireframe/luồng màn hình | [`ux/`](ux/) | `ui-ux-designer` (plugin `developer`) | Mới mở — 1 đặc tả mẫu (màn Tu Luyện chính + overlay Đột phá) |

**Lore quest:** [`../lore/quests/`](../lore/quests/) — 1 quest mẫu ("Khai Linh Nhập Đạo", onboarding R0→R1).

> 3 mục trên (Content/UX/quest) là **nội dung mẫu đơn giản** (founder yêu cầu
> 2026-12-04: tự tham khảo web + tự sáng tạo trước, founder bổ sung sau) — chỉ
> phủ 1 lát cắt nhỏ (R1 Luyện Khí, 1 quest, 1 màn hình), KHÔNG đại diện độ phủ
> đầy đủ của domain. Mở rộng tiếp khi cần.

## Điểm giao domain (cross-domain decisions)

Các quyết định cắt ngang nhiều domain (ví dụ: economy đề xuất sink tài nguyên
khi tẩu hỏa, progression duyệt và cập nhật định nghĩa chính thức) được ghi lại
ở **Changelog của file sở hữu chính** (file nào định nghĩa cơ chế đó là nguồn
sự thật), kèm dòng tham chiếu chéo ở file phía bên kia. Không có quyết định
nào chỉ tồn tại trong hội thoại — nếu ảnh hưởng tới số liệu/cơ chế, phải vào
Changelog của file liên quan.

## Nguyên tắc đọc tài liệu (nhắc lại từ `CLAUDE.md`)

- Mọi số liệu đánh dấu "illustrative/cần playtest/cần simulation" là **chưa
  lock**, không đưa vào code/spreadsheet chính thức.
- Mỗi agent chỉ sở hữu đúng 1 domain — khi 1 file đề xuất số liệu thuộc domain
  khác, số đó là **placeholder chờ xác nhận**, không phải quyết định cuối.
