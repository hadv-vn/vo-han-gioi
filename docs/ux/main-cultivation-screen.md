# Đặc tả UI/UX: Màn hình Tu Luyện chính & Overlay Đột phá đại cảnh giới

> **Nguồn tham khảo:** khảo sát pattern UI phổ biến ở các idle cultivation game (dạng "Cultivate
> screen" mobile portrait, "Next Steps card", resource bar phụ dạng dải mỏng, popup welcome-back,
> overlay nghi thức tách khỏi màn chính) — dùng TINH THẦN pattern, không copy UI của game cụ thể nào.
> **Neo cơ chế vào:** `docs/progression/core-loop-and-realms.md` (mục "Chi tiết vòng lặp cốt lõi",
> "Cái gì tự động (idle) vs chủ động (active)", "Điều kiện & nghi thức đột phá", "Tầng sâu / Cực
> cảnh") và `docs/economy/resources.md` (Linh Nguyên Đột Phá — ĐP, Hộ Đạo Phù, Định Tâm Đan, Khí
> Vận/Cơ Duyên).

LƯU Ý: Đây là đặc tả wireframe dạng TEXT có cấu trúc, KHÔNG phải file ảnh/mockup trực quan hay file
Figma/Sketch thật.

**ĐÂY LÀ ĐẶC TẢ ĐƠN GIẢN / NỘI DUNG MẪU — file đầu tiên của `docs/ux/`.** Chỉ cover đúng 2 màn hình
được giao (Màn hình Tu Luyện chính + Overlay Đột phá đại cảnh giới), path **Luyện Khí** (path build
trước nhất theo Roadmap GDD). Founder tự mở rộng thêm màn hình khác (Thí Luyện, Trang bị, 3 path còn
lại...) sau — xem mục "Ngoài phạm vi".

## Bối cảnh (đã khảo sát)

- **Đối tượng dùng:** người chơi mobile, chơi 1 tay, phần lớn thời gian ở idle layer (tu luyện tự
  động), ghé màn hình này nhiều lần/ngày để "thu hoạch" + bấm vài hành động chủ động ngắn (đúng mô
  hình Micro loop 2–10 phút trong GDD).
- **Design system/component có sẵn:** `Glob` trên `docs/` và toàn repo cho thấy **chưa có code/UI
  component thật** — project hiện ở giai đoạn thiết kế (GDD/lore/combat/economy dạng Markdown), chưa
  có stack kỹ thuật/design token nào tồn tại. `docs/ux/` trước đây chưa tồn tại (file này tạo folder
  lần đầu). Vì vậy các pattern dưới đây là **đề xuất mới theo nguyên tắc UX phổ biến + tham khảo idle
  game nêu trên, cần founder xác nhận/chỉnh** — không có pattern cũ nào để tái dùng.

## Danh sách màn hình

1. Màn hình Tu Luyện chính (Main Cultivation Screen)
2. Overlay Đột phá đại cảnh giới (Major Breakthrough Ritual Overlay)

---

## Màn hình: Tu Luyện chính (Main Cultivation Screen)

- **Mục đích:** nơi người chơi quay lại thường xuyên nhất — xem tiến độ tu luyện, thu hoạch exp
  offline, và chọn đúng 1 hành động chủ động quan trọng tiếp theo (tầng nhỏ / đại cảnh giới / thí
  luyện).
- **Bố cục (ASCII, mobile portrait, top→bottom):**

```
┌─────────────────────────────────────────┐
│ [Avatar]  Path: Luyện Khí                │  ← Header
│           Cảnh giới hiện tại: LK-Mốc R   │
├─────────────────────────────────────────┤
│ EXP  ▓▓▓▓▓▓▓▓▓░░░░░░  62%  (Tầng t/9)    │  ← Resource chính (EXP)
│ Linh Nguyên Đột Phá ▓▓░░░░░░  18%        │  ← dải MỎNG, NGAY DƯỚI, không ngang hàng
├─────────────────────────────────────────┤
│ ┌───────────────────────────────────┐   │
│ │ 🔔 NEXT STEPS CARD (động theo trạng │   │  ← 1 thẻ nổi bật, đúng 1 gợi ý
│ │ thái — xem bảng dưới)              │   │
│ └───────────────────────────────────┘   │
├─────────────────────────────────────────┤
│  [ Thu hoạch ]  [ Đột phá tầng nhỏ ]      │  ← 2 nút hàng 1 (tác động nhẹ)
│  [     Đột phá đại cảnh giới ⚠️     ]     │  ← nút riêng hàng 2, màu cảnh báo,
│                                           │    to hơn, tách biệt rõ 2 nút trên
├─────────────────────────────────────────┤
│  [ Vào Thí Luyện 🗝 ]  (khoá nếu chưa đủ) │  ← lối vào combat, gate theo cảnh giới
└─────────────────────────────────────────┘
```

- **Thành phần chính:**
  - **Header:** avatar/tên path (Luyện Khí) + nhãn cảnh giới hiện tại (placeholder `LK-Mốc R`, chờ
    lore đặt tên chính thức).
  - **Resource EXP (chính):** progress bar lớn = `exp hiện tại / EXP_cần(R, t)`; hiển thị số tầng
    `t/9` khi ở tầng chuẩn, hoặc `t/36` (có nhãn "Tầng sâu") khi người chơi đang trì hoãn đột phá.
  - **Resource Linh Nguyên Đột Phá — ĐP (phụ):** dải MỎNG ngay dưới EXP bar (không làm bar to ngang
    hàng — đúng pattern tham khảo), = `ĐP hiện tại / Cost_đột_phá(R)`. Chỉ hiển thị có ý nghĩa từ
    tầng ≥9 (lúc gần đủ điều kiện đột phá đại cảnh giới); ở tầng <9 hiển thị mờ nhẹ nhưng KHÔNG ẩn
    (người chơi vẫn thấy ĐP đang tích lũy nền).
  - **Next Steps card:** 1 thẻ động, chỉ hiện ĐÚNG 1 gợi ý ưu tiên nhất tại một thời điểm (logic ưu
    tiên ở bảng Success state dưới) — bấm vào card = tương đương bấm nút hành động được gợi ý.
  - **3 nút hành động:**
    - `[Thu hoạch]` — nhận exp (+ĐP, vì cùng 1 tick idle sinh cả hai theo economy doc 2.1) tích lũy
      lúc offline. Khi bấm, hiện **mini-modal kết quả thu hoạch** ngay trong màn hình (không phải
      overlay riêng) dạng: "Bạn vắng mặt X giờ (hiệu lực, cap 12h) → +Y EXP, +Z Linh Nguyên" rồi tự
      cộng vào 2 resource bar.
    - `[Đột phá tầng nhỏ]` — tông màu an toàn (ví dụ xanh), tức thì, không overlay, không confirm
      (tỉ lệ 100%, GDD xác nhận không rủi ro).
    - `[Đột phá đại cảnh giới]` — tông màu CẢNH BÁO (vàng/đỏ cam) + icon ⚠️, kích thước to hơn 2 nút
      trên, tách riêng 1 hàng — chủ đích để KHÁC biệt rõ với nút tầng nhỏ (đây là hành động có rủi
      ro, mở Overlay riêng, không đổi số ngay trên màn chính).
  - **Lối vào Thí Luyện:** 1 nút/card ở cuối màn hình, gate theo điều kiện cảnh giới (ngoài phạm vi
    thiết kế chi tiết màn Thí Luyện — xem "Ngoài phạm vi").

#### Trạng thái màn hình

| Trạng thái | Hiển thị |
|---|---|
| Loading | Khi mở app / đang đồng bộ tiến độ: skeleton cho 2 resource bar + Next Steps card (dạng khung xám nhấp nháy), 3 nút hành động disable tạm, không cho bấm tới khi dữ liệu tải xong. |
| Empty | Người chơi hoàn toàn mới (chưa khai mở linh căn, đang ở Phàm Giới R0 — xem GDD mục Hệ thống Cảnh giới): ẩn EXP/ĐP bar thật, thay bằng 1 card onboarding "Khai mở linh căn để bắt đầu tu luyện" + nút `[Bắt đầu tu luyện]` duy nhất (hành động gợi ý rõ, không có 3 nút hành động chuẩn vì chưa có cảnh giới). |
| Error | Không tải được tiến độ (lỗi lưu trữ/đồng bộ): hiện thông báo "Không thể tải tiến độ tu luyện" + nút `[Thử lại]`; ẩn toàn bộ resource bar/nút hành động (không hiển thị số liệu có thể sai) cho tới khi tải lại thành công. |
| Success | Hiển thị đầy đủ như bố cục trên. **Logic Next Steps card (ưu tiên theo thứ tự, chỉ hiện 1):** (1) nếu có exp/ĐP offline chưa thu hoạch → "Đã tích lũy khi vắng mặt — Thu hoạch ngay"; (2) else nếu tầng <9 và exp đủ → "Đủ EXP — Đột phá tầng nhỏ ngay"; (3) else nếu tầng ≥9 và đủ cả EXP + ĐP → "Đủ điều kiện Đột phá đại cảnh giới!"; (4) else nếu tầng ≥9 nhưng thiếu ĐP → "Còn thiếu {X} Linh Nguyên — tu luyện thêm hoặc vào Thí Luyện"; (5) else (đang tích lũy bình thường) → "Đang tu luyện... quay lại sau". |

#### Quy tắc validate / điều kiện nút hành động

Màn hình này không có ô nhập liệu (text input) — các "quy tắc validate" tương đương ở đây là **điều
kiện kích hoạt (enable/disable) của 3 nút hành động**:

| Nút / hành động | Rule kích hoạt | Trạng thái khi KHÔNG đủ điều kiện (disabled) |
|---|---|---|
| `Thu hoạch` | Có exp/ĐP offline tích lũy chưa nhận (>0) | Nút ẩn hoặc xám, không có badge thông báo; không chiếm chỗ ưu tiên trên Next Steps card |
| `Đột phá tầng nhỏ` | `exp hiện tại ≥ EXP_cần(R, t)` VÀ `t < 9` (hoặc `t < 36` nếu đang tích tầng sâu) | Nút xám, nhãn phụ "Cần thêm {X} EXP" hiện dưới nút |
| `Đột phá đại cảnh giới` | `t ≥ 9` VÀ `exp ≥ EXP_cần(R, t)` VÀ `ĐP ≥ Cost_đột_phá(R)` | Nút xám + 1 trong 3 nhãn phụ tùy nguyên nhân: "Chưa đạt tầng 9" / "Cần thêm {X} EXP" / "Cần thêm {Y} Linh Nguyên" — chỉ hiện ĐÚNG nguyên nhân còn thiếu, không hiện chung "chưa đủ điều kiện" mơ hồ |
| `Vào Thí Luyện` | Cảnh giới hiện tại ≥ ngưỡng mở Giới/thí luyện tương ứng (số ngưỡng cụ thể thuộc `combat-designer`/`cultivation-progression-designer`, chưa thiết kế ở đây) | Icon khóa 🔒 + nhãn "Mở khoá tại cảnh giới {X}" |

---

## Màn hình: Overlay Đột phá đại cảnh giới (Major Breakthrough Ritual Overlay)

- **Mục đích:** tách hành động đột phá đại cảnh giới (có rủi ro tẩu hỏa nhập ma) ra khỏi màn chính
  để tạo cảm giác "nghi thức"/cao trào đúng tinh thần GDD, đồng thời bắt người chơi xác nhận rõ rủi
  ro trước khi tiêu tài nguyên.
- **Mở từ:** bấm nút `[Đột phá đại cảnh giới]` ở màn chính (chỉ khi nút đã enabled).
- **Bố cục (ASCII — overlay phủ trên màn chính, nền làm mờ/dim phía sau):**

```
┌─────────────────────────────────────────┐
│   ĐỘT PHÁ ĐẠI CẢNH GIỚI          [X]     │
│   LK-Mốc R  →  LK-Mốc R+1                 │
├─────────────────────────────────────────┤
│   Tỉ lệ thành công: 75%  ⚠️               │
│   ✓ Đủ EXP     ✓ Đủ Linh Nguyên          │
│   ⚠️ Thất bại = Tẩu hỏa nhập ma           │
│      (mất 1 phần EXP + Linh Nguyên,       │
│       KHÔNG mất cảnh giới)                │
│   [nếu đang tích tầng sâu: cảnh báo riêng │
│    "Thất bại sẽ mất tiến độ tầng sâu"]    │
├─────────────────────────────────────────┤
│        [ Huỷ ]     [ Xác nhận Đột phá ]   │
└─────────────────────────────────────────┘
```

- **Thành phần chính:**
  - Tiêu đề + mũi tên cảnh giới hiện tại → cảnh giới kế.
  - Tỉ lệ thành công hiện tại (`P_success(R)`, lấy đúng giá trị hệ thống trả về — UI không tự tính).
  - 2 checkmark điều kiện (EXP/ĐP đã đủ — vì đã qua gate ở màn chính, 2 dòng này chỉ mang tính xác
    nhận lại, tăng cảm giác an tâm trước khi bấm).
  - Dòng cảnh báo rủi ro rõ ràng, có icon ⚠️, mô tả đúng hậu quả thật (không mơ hồ): mất 1 phần EXP
    tầng hiện tại + 1 phần Linh Nguyên đang tích, **không mất cảnh giới**.
  - Nếu người chơi đang ở tầng sâu (t>9, đã trì hoãn đột phá để tích Cơ Duyên): thêm 1 dòng cảnh báo
    **riêng, nổi bật hơn** — thất bại ở nhánh này mất luôn phần tích lũy tầng sâu (rớt về quanh tầng
    9), vì đây là canh bạc opt-in rủi ro cao hơn (đúng GDD mục "Nghịch Thiên Tích Luỹ").
  - 2 nút: `[Huỷ]` (đóng overlay, không tiêu gì) và `[Xác nhận Đột phá]` (nút chính, màu cảnh báo,
    cần bấm rõ ràng — pattern "confirm hành động nguy hiểm", không để lỡ tay).

#### Trạng thái màn hình

| Trạng thái | Hiển thị |
|---|---|
| Loading / Đang xử lý | Sau khi bấm `Xác nhận Đột phá`: overlay chuyển sang khung "nghi thức" — hiệu ứng ngắn (spinner/ánh sáng tụ, 1–2 giây), nhãn "Đang đột phá..."; 2 nút bị ẩn/disable, chặn nút back của hệ thống để không thoát giữa nghi thức (chủ đích tạo khoảnh khắc, không phải lỗi UX). |
| Empty | Không áp dụng theo nghĩa "không có dữ liệu" (đây là overlay hành động, không phải danh sách) — ghi rõ để không bỏ sót theo nguyên tắc 4-trạng-thái, nhưng không có nội dung tương ứng. |
| Error | Nếu hệ thống không xử lý được kết quả đột phá (lỗi lưu tiến độ/đồng bộ — giả định có thành phần server-authoritative, xem mục Giả định): hiện "Không thể xử lý đột phá, vui lòng thử lại" + nút `[Thử lại]`; **tài nguyên (EXP/ĐP) giữ nguyên chưa bị trừ** cho tới khi có kết quả thật, tránh mất tài nguyên oan. |
| Success — 2 nhánh kết quả | **(a) Thành công:** đổi tông sang ăn mừng ngắn (màu vàng/ánh sáng ấm), hiện cảnh giới mới + tầng reset về 1; nếu vừa rời tầng sâu, hiện animation hé lộ `ActualBonus` rơi vào đâu trong range (Cơ Duyên) — flavor "kỳ ngộ". Nút `[Tuyệt vời!]` đóng overlay, về màn chính với số liệu mới. **(b) Thất bại (Tẩu hỏa nhập ma):** tông màu TRẦM/ẤM (không dùng đỏ gắt/hiệu ứng vỡ màn hình — tránh gây bực bội quá đà, đúng tinh thần anti-rage-quit), copy đồng cảm ví dụ "Tẩu hỏa nhập ma — hãy dưỡng thương rồi thử lại sau". Hiển thị breakdown phạt RÕ RÀNG, tách dòng: "−20% EXP tầng hiện tại", "−30% Linh Nguyên Đột Phá đang tích", và dòng khẳng định nổi bật riêng "Cảnh giới của bạn được giữ nguyên, không mất tiến độ nền" (đúng nguyên tắc anti-rage-quit GDD). Nếu vừa thất bại ở nhánh tầng sâu, thêm dòng riêng "Mất tiến độ tầng sâu, trở về tầng 9" — tông thẳng thắn nhưng không đổ lỗi người chơi. Nút `[Đã hiểu, tiếp tục tu luyện]` đóng overlay, về màn chính (idle tiếp tục chạy ngay). |

#### Quy tắc validate / điều kiện nút hành động

| Nút / hành động | Rule | Ghi chú |
|---|---|---|
| `Xác nhận Đột phá` | Luôn enabled khi overlay mở ở trạng thái pre-confirm (điều kiện EXP/ĐP đã được validate trước khi mở overlay từ màn chính) | **Edge case cần xác nhận:** nếu có tick idle chạy giữa lúc overlay đang mở làm thay đổi số liệu (hiếm, vì mở overlay là hành động chủ động ngắn) — xem mục Giả định; đề xuất: giữ nguyên số liệu đã "chụp" lúc mở overlay, không re-validate real-time để tránh nút nhảy trạng thái giữa lúc người chơi đang đọc cảnh báo |
| `Huỷ` | Luôn enabled ở trạng thái pre-confirm | Đóng overlay, không tiêu EXP/ĐP, không tính là 1 lần "thử" |
| `Thử lại` (error state) | Luôn enabled | Gọi lại đúng request đột phá, không tiêu tài nguyên 2 lần |

---

## Sơ đồ luồng màn hình

```mermaid
flowchart TD
  A[Main: Loading] -->|tải xong| B[Main: Success]
  A -->|lỗi tải| AE[Main: Error — Thử lại]
  AE -->|nhấn Thử lại| A
  A -->|người chơi mới, R0| AZ[Main: Empty — Khai mở linh căn]
  AZ -->|nhấn Bắt đầu tu luyện| B

  B -->|nhấn Thu hoạch| B1[Mini-modal kết quả thu hoạch]
  B1 -->|đóng| B

  B -->|đủ EXP tầng + t<9, nhấn Đột phá tầng nhỏ| B2[Main: tầng +1, cập nhật tức thì]
  B2 --> B

  B -->|t>=9 + đủ EXP + đủ ĐP, nhấn Đột phá đại cảnh giới| C[Overlay: Pre-confirm]
  C -->|nhấn Huỷ| B
  C -->|nhấn Xác nhận Đột phá| D[Overlay: Đang xử lý nghi thức]
  D -->|lỗi xử lý| DE[Overlay: Error — Thử lại]
  DE -->|nhấn Thử lại| D
  D -->|roll thành công| E[Overlay: Thành công — ăn mừng]
  D -->|roll thất bại| F[Overlay: Thất bại — Tẩu hỏa nhập ma]
  E -->|nhấn Tuyệt vời!| B
  F -->|nhấn Đã hiểu, tiếp tục tu luyện| B

  B -->|cảnh giới đủ ngưỡng, nhấn Vào Thí Luyện| G[Thí Luyện/Combat — NGOÀI PHẠM VI]
  B -->|chưa đủ ngưỡng| B3[Tooltip: Mở khoá tại cảnh giới X]
  B3 --> B
```

---

## Khả năng tiếp cận (Accessibility)

- **Label rõ ràng, không chỉ dựa màu/icon:** nút `Đột phá đại cảnh giới` phải có text rõ "Đột phá đại
  cảnh giới (rủi ro)" đi kèm icon ⚠️, không chỉ dựa vào màu cảnh báo (người mù màu không phân biệt
  được màu xanh/vàng của 2 nút đột phá nếu chỉ dựa màu).
- **Độ tương phản trạng thái lỗi/cảnh báo:** màu nền overlay thất bại (tông trầm/ấm theo thiết kế
  anti-rage-quit) vẫn phải đạt tỉ lệ tương phản văn bản/nền tối thiểu tương đương WCAG AA (≥4.5:1 cho
  text thường) — "tông ấm" không đồng nghĩa với chữ mờ khó đọc.
- **Thao tác bàn phím/phím cứng (cho phiên bản có hỗ trợ, ví dụ emulator/PC port sau):** 2 nút chính
  trong overlay (`Huỷ` / `Xác nhận Đột phá`) phải nhận focus theo thứ tự tab hợp lý, `Esc` tương đương
  `Huỷ` ở trạng thái pre-confirm (không tương đương `Huỷ` ở trạng thái đang xử lý — chủ đích chặn thoát
  giữa nghi thức).
  khóa `[Vào Thí Luyện]` phải focus được bằng bàn phím và đọc được trạng thái khóa qua
  label text, không chỉ icon 🔒.
- **Thông báo lỗi gắn với đúng thành phần (khái niệm `aria-describedby`):** nhãn phụ "Cần thêm {X}
  EXP" / "Cần thêm {Y} Linh Nguyên" dưới nút disabled phải được screen reader đọc kèm theo khi focus
  vào nút đó, không phải 1 text rời rạc tách biệt khỏi nút.
- **Next Steps card** phải có text mô tả đầy đủ cho screen reader (không chỉ icon 🔔), vì đây là
  thành phần hướng dẫn hành động quan trọng nhất của màn hình.

## Giả định đã đưa ra

- Harvest ("Thu hoạch") hiển thị kết quả bằng **mini-modal trong màn chính**, KHÔNG tách thành 1 popup
  "Chào mừng trở lại" toàn màn hình riêng như pattern tham khảo — vì task giới hạn đúng 2 màn hình.
  Nếu founder muốn 1 popup welcome-back đầy đủ (ví dụ hiện ngay khi mở app, trước cả khi thấy màn
  chính), đây là mở rộng cần thiết kế thêm (xem "Ngoài phạm vi").
- Giả định có khả năng hệ thống đột phá là **server-authoritative** (cần trạng thái Error + Thử lại
  cho overlay) — nếu thực tế mọi tính toán chỉ chạy client-side (idle game thuần local), trạng thái
  Error ở overlay ít khả năng xảy ra hơn nhưng vẫn giữ lại theo nguyên tắc "mọi hành động có thể thất
  bại phải có trạng thái tương ứng".
- Số liệu `P_success`, `Cost_đột_phá`, `%phạt khi tẩu hỏa` hiển thị trong wireframe là **ví dụ minh
  họa theo số illustrative hiện có trong GDD/economy** (chưa lock theo simulation) — UI chỉ hiển thị
  đúng con số hệ thống trả về tại thời điểm đó, không tự định nghĩa lại.
- Ngưỡng cảnh giới mở khóa Thí Luyện chưa có số cụ thể trong 2 tài liệu đã đọc — để placeholder
  `{X}`, chờ `combat-designer`/`cultivation-progression-designer` xác nhận.

## Ngoài phạm vi (nếu có)

- Popup "Chào mừng trở lại" đầy đủ (toàn màn hình, hiện ngay lúc mở app) — hiện gộp vào mini-modal
  thu hoạch trong màn chính, có thể tách riêng nếu founder muốn nhấn mạnh hơn.
- Màn hình/overlay Thí Luyện (Combat) — chỉ thiết kế lối vào (gate), chưa thiết kế nội dung màn combat.
- UI sử dụng Hộ Đạo Phù / Định Tâm Đan trước khi đột phá (có tồn tại theo economy doc nhưng chưa
  thiết kế luồng chọn dùng vật phẩm trong overlay).
- Tab chuyển đổi giữa 4 lộ trình tu luyện (Luyện Khí/Luyện Thể/Ma Pháp/Dị Nhân) — chỉ thiết kế cho
  path Luyện Khí (path build trước nhất theo Roadmap GDD).
- Màn hình cổng phi thăng Giới (nghi thức "độ kiếp" nặng hơn đột phá đại cảnh giới thường) — cơ chế
  tương tự nhưng rủi ro/nhãn khác, chưa thiết kế riêng.
- Trang bị, inventory, settings, profile.

## Bước tiếp theo gợi ý

- Nếu cần số liệu thật cho ngưỡng mở Thí Luyện / stat combat tier, phối hợp `combat-designer` và
  `cultivation-progression-designer` (đây là UI, không tự quyết số).
- Nếu muốn mở rộng popup welcome-back đầy đủ hoặc thiết kế màn Thí Luyện, lặp lại quy trình này với
  `ui-ux-designer` cho từng màn hình tiếp theo.
- Dev tự code UI theo đặc tả này khi project có stack kỹ thuật; đặc tả này không phải code thật.
