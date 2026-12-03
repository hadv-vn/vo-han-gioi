# GDD — Core Loop & Hệ thống Cảnh giới

> Chủ sở hữu tài liệu: `cultivation-progression-designer`.
> Phạm vi: Core gameplay loop, hệ thống cảnh giới, công thức tăng trưởng (exp/tốc độ tu luyện/chi phí đột
> phá ở mức khái niệm), progression pacing.
> **NGOÀI phạm vi** (chỉ tham chiếu, không tự quyết số liệu): công thức sát thương/skill/AI combat
> (`combat-designer`), tiền tệ/giá/IAP/gacha (`game-economy-designer`), tên gọi lore chính thức
> (`xianxia-narrative-writer`).
>
> **Lưu ý quan trọng:** Đây là bản thiết kế đang tiến hoá. Mọi con số dưới đây là **giá trị minh hoạ
> (illustrative)** để kiểm tra hình dạng đường cong bằng mắt, **CHƯA phải số production**. Không được lock
> vào code trước khi chạy mô phỏng (xem mục Open Questions & Giả định). Mọi tên cảnh giới, **tên Giới (map),
> tên lộ trình tu luyện, tên nhánh rủi ro** là **placeholder** chờ `xianxia-narrative-writer` đặt tên
> chính thức.
>
> **Cập nhật 2026-11-28 (quyết định founder — vòng 1):** Thiết kế được MỞ RỘNG lớn so với bản gốc "10×9 + prestige":
> (1) thêm **đa lộ trình tu luyện** (luyện khí / luyện thể / ma pháp / dị nhân — pha trộn xianxia +
> fantasy phương Tây); (2) thay **Chuyển sinh/Độ Kiếp (prestige)** bằng **hệ thống Đa Giới** (nhiều map
> lớn mở khoá theo cảnh giới); (3) thêm cơ chế **tầng sâu / cực cảnh** (trì hoãn đột phá để tích luỹ mạnh
> hơn, tối đa tầng 36, đánh đổi risk/reward). Chi tiết ở các mục tương ứng; phần thay đổi so với bản chốt
> "10×9" được đánh dấu rõ.
>
> **Cập nhật 2026-11-28 (quyết định founder — vòng 2, chốt 4 câu hỏi mở):**
> - **PATH-1 → chọn Model B:** mỗi lộ trình tu luyện có **ladder cảnh giới + tên gọi + exp curve RIÊNG
>   hoàn toàn** (không dùng chung). Giữ CHUNG khung Giới/world-gating (nay 8 Giới) để không thiết kế world 4 lần.
>   Founder đã xác nhận biết Model B tốn **~4× công lore/balance/simulation** so với Model A. **Build theo
>   thứ tự: Luyện Khí trước (test core loop), rồi mới 3 path còn lại.**
> - **ASSUMP-2 → KHÔNG hard-code 16:** số đại cảnh giới mỗi Giới là **tham số data-driven** founder tự chỉnh
>   sau. Công thức viết tổng quát theo biến `R` (cảnh giới toàn cục trong 1 path). Bảng số lượng hiện tại
>   chỉ là **PLACEHOLDER**.
> - **ASSUMP-3 → retention = world-gating:** cơ chế retention CHÍNH đã chốt là "tu tới cảnh giới nào thì mở
>   map Giới tương ứng". Season/leaderboard/đạo tâm **hạ xuống thành ý tưởng mở rộng tương lai tuỳ chọn**,
>   KHÔNG cần ở bản đầu.
> - **ASSUMP-4 → thay Bonus/Risk cố định bằng "Cơ Duyên":** tầng sâu quyết định **RANGE** tiềm năng
>   (biên trên/dưới), **Cơ Duyên** (vận số ngẫu nhiên/tích luỹ) quyết định **điểm rơi thực tế** trong range.
>   Không còn đường cong bonus tất định; risk (tẩu hoả) vẫn giữ.

---

## Tổng quan Gameplay Loop

### Mô hình 3 vòng lặp lồng nhau

| Vòng lặp | Chu kỳ điển hình | Người chơi làm gì | Hệ thống tự động làm gì |
|---|---|---|---|
| **Micro loop** (vài phút) | 2–10 phút | Mở app, nhận exp offline tích luỹ, bấm **Đột phá tầng nhỏ**, nhận milestone nhỏ | Tu luyện sinh exp liên tục (online + offline) |
| **Meta loop** (vài giờ → vài ngày) | 0.5–3 ngày | Vào **Thí luyện/Combat** khi đủ điều kiện, nhận thưởng progression, đột phá **đại cảnh giới** (có nghi thức/rủi ro); quyết định **đột phá ngay (tầng 9) hay tích luỹ tầng sâu** để mạnh hơn | Tích luỹ exp, tích luỹ tài nguyên đột phá theo thời gian |
| **Macro loop / Thăng Giới** (vài tuần → tháng) | nhiều tuần–tháng | Hoàn thành khoảng cảnh giới của 1 **Giới** → **Phi thăng sang Giới kế** (map mới + lộ trình/thí luyện/quái mới + 1 nấc tăng tốc tu luyện) | Mở khoá Giới mới, nội dung mới, công pháp mới |

### Chi tiết vòng lặp cốt lõi

```
          ┌──────────────────────────────────────────────────────────┐
          │                                                          │
          ▼                                                          │
   [TU LUYỆN (idle)] ──exp đầy tầng──▶ [ĐỘT PHÁ CẢNH GIỚI] ──┐       │
   tự động, online+offline            chủ động bấm           │       │
                                      (đại cảnh giới: rủi ro)│       │
                                                             ▼       │
                                               [THÍ LUYỆN / COMBAT]  │
                                               chủ động, turn-based  │
                                                             │       │
                                                             ▼       │
                                                        [THƯỞNG] ────┘
                                               exp / vật phẩm đột phá /
                                               mở khoá nội dung
```

### Cái gì tự động (idle) vs cái gì chủ động (active)

**Tự động (idle layer):**
- Sinh exp tu luyện theo thời gian (online liên tục, offline theo tỉ lệ giảm + cap giờ).
- Tích luỹ tài nguyên đột phá theo thời gian (loại tài nguyên do `game-economy-designer` định nghĩa — xem
  Open Questions).

**Chủ động (active layer) — các điểm "chạm" tạo cảm giác tiến bộ & cao trào:**
1. **Nhận exp offline** khi mở lại app (một nút "Thu hoạch" — tạo khoảnh khắc reward khi quay lại).
2. **Đột phá tầng nhỏ (tiểu cảnh giới):** gần như tức thì, tỉ lệ thành công 100%, chỉ cần đủ exp. Đây là
   "kẹo nhỏ" (dopamine nhịp ngắn), bấm là lên.
3. **Đột phá đại cảnh giới:** nghi thức có chủ đích — cần đủ exp + tài nguyên đột phá, **có tỉ lệ rủi ro**
   (tẩu hoả nhập ma) để tạo drama. Đây là cao trào nhịp trung hạn.
3b. **Quyết định tầng sâu (trì hoãn đột phá):** khi đạt đỉnh (tầng 9), người chơi có thể CHỌN chưa đột phá
   mà tu luyện sâu hơn (tầng 10…36) để nhận thưởng tăng trưởng lớn hơn khi đột phá, đổi lấy rủi ro tăng
   dần. Đây là điểm ra quyết định risk/reward chủ động (xem mục Tầng sâu / Cực cảnh).
4. **Vào Thí luyện/Combat:** cổng mở theo điều kiện cảnh giới; người chơi chủ động chọn trận; thắng để lấy
   thưởng progression + first-time-clear bonus.
5. **Phi thăng sang Giới mới:** quyết định lớn nhịp dài hạn — khi đạt trần cảnh giới của một Giới, vượt
   **cổng phi thăng** (nghi thức "độ kiếp" nặng) để sang Giới kế: map mới, nội dung mới, nấc tăng tốc tu
   luyện. **Không reset tiến độ** (khác prestige) — đây là "cảm giác đổi mới" thay cho Chuyển sinh.

**Nguyên tắc nhịp:** idle lo phần "chờ", active lo phần "cảm xúc". Không bao giờ để người chơi mở app mà
không có ít nhất 1 hành động chủ động đáng giá (thu hoạch, đột phá, hoặc 1 trận thí luyện).

### Điểm nối idle layer ↔ combat layer (mức hệ thống, KHÔNG phải công thức)

- Mỗi **đại cảnh giới** mở khoá một **bậc sức mạnh combat** (combat tier). Tức cảnh giới là "thước đo sức
  mạnh" mà combat-designer dùng làm input.
- Tiểu cảnh giới (tầng nhỏ) cung cấp các nấc tăng chỉ số mượt hơn giữa 2 bậc lớn.
- **Quan hệ ở mức hệ thống** (progression định nghĩa): "lên 1 đại cảnh giới ⇒ người chơi bước vào 1 power
  tier mới của combat". **Con số chính xác** (chỉ số nhảy bao nhiêu, scaling sát thương) **thuộc
  `combat-designer`** — xem Open Questions CB-1, CB-2.

---

## Đa Lộ Trình Tu Luyện (Cultivation Paths)

> **Quyết định founder (2026-11-28):** game pha trộn **xianxia + fantasy phương Tây** (đúng chữ "huyền ảo"
> founder thích). Có **4 lộ trình tu luyện** chạy song song trong cùng thế giới. Đây là quyết định kiến
> trúc lớn thay cho "1 ladder đơn giản" của bản gốc.

### 4 lộ trình (path) — vai trò ở mức PROGRESSION

| # | Lộ trình (placeholder) | Bản sắc tu luyện | Flavor hướng tới (mức khái niệm — số cụ thể là combat) |
|---|---|---|---|
| 1 | **Luyện Khí** (tu linh/pháp lực) | Hấp thu linh khí, luyện pháp lực truyền thống | Thiên về linh lực / sát thương kỹ năng / tầm xa |
| 2 | **Luyện Thể** (thể tu) | Tôi luyện thể xác, khí huyết | Thiên về HP / DEF / cận chiến bền |
| 3 | **Ma Pháp** (magic phương Tây) | Hệ thống nguyên tố/phép thuật fantasy | Thiên về hiệu ứng nguyên tố / debuff / kiểm soát |
| 4 | **Dị Nhân** (bloodline/đột biến) | Năng lực đặc biệt bẩm sinh/huyết mạch | Thiên về **cơ chế đặc biệt riêng** (passive/biến dị, không theo khuôn 3 path kia) |

> Các từ "thiên về HP/linh lực/debuff…" là **định hướng bản sắc ở mức hệ thống**, KHÔNG phải con số
> stat/sát thương. Giá trị stat từng path **thuộc `combat-designer`** — xem CB-5, CB-6.

### Mô hình ĐÃ CHỐT (B) — mỗi path có ladder + tên + exp curve RIÊNG (founder quyết PATH-1, 2026-11-28)

> **Founder đã chọn Model B, bác Model A tôi từng đề xuất mặc định.** Mỗi lộ trình tu luyện có **hệ thống
> cảnh giới, tên gọi, nghi thức đột phá, SỐ đại cảnh giới và công thức exp/nhịp tăng trưởng RIÊNG HOÀN
> TOÀN** — không dùng chung ladder/exp curve. Bản sắc nhập vai cao hơn hẳn Model A.
>
> **Đánh đổi founder đã xác nhận biết:** Model B tốn **~4× công việc** so với Model A — 4 bộ lore cảnh giới,
> 4 công thức exp/pacing phải cân bằng riêng, 4 lần simulation, và rủi ro 1 path "nhanh/mạnh hơn" gây lệch
> meta. Đây **không** phải lựa chọn tình cờ: founder chấp nhận chi phí này để đổi lấy chiều sâu bản sắc.

**Nguyên tắc kiến trúc của Model B (để kiểm soát chi phí ~4×):**

1. **CHUNG khung thế giới (world-structure dùng lại 1 lần, KHÔNG thiết kế 4 lần):** cả 4 path đều chạy
   trong **cùng 8 Giới** (Phàm / Tu Chân / Linh / Tiên / Thần / Hỗn Độn / Hồng Mông / Bản Nguyên) với
   **cùng logic gating** (Giới mở khi đạt khoảng cảnh giới tương ứng) và **cùng số cổng phi thăng** (6 cổng
   giữa các Giới tu luyện + 1 cổng onboarding Phàm→Tu Chân). Nhờ vậy map/world/retention chỉ thiết kế MỘT
   lần, dùng chung cho mọi path.

2. **RIÊNG ladder cảnh giới mỗi path (gameplay/cấu trúc — việc của tôi):** mỗi path tự định nghĩa:
   - **Số đại cảnh giới** của riêng mình (có thể KHÁC nhau giữa các path — xem bảng dưới).
   - **Nhịp tăng trưởng & công thức exp riêng** (`EXP_cần` dùng bộ hệ số `B0, M, k` RIÊNG mỗi path).
   - **Cách chia tầng** (mặc định 9 tầng chuẩn + tầng sâu, nhưng path có cơ chế đặc thù — như Ma Pháp —
     có thể dùng mô hình "cấp độ pháp thuật" khác).
   Ràng buộc chung duy nhất: ladder của mỗi path phải **lấp đầy đúng 7 Giới tu luyện** (Tu Chân → Bản
   Nguyên; Phàm Giới là R0 pre-cultivation dùng chung, không nằm trong ladder path), để cổng phi thăng rơi
   đúng ranh giới Giới dùng chung.

3. **RIÊNG tên gọi (lore — việc của `xianxia-narrative-writer`, tôi chỉ đặt PLACEHOLDER):** tôi chỉ dùng
   nhãn `"<Path> - Mốc k"` / `"<Path> - Rank k"`. Đặt tên chính thức (Hán-Việt cho Luyện Khí/Luyện Thể;
   thuật ngữ phương Tây cho Ma Pháp; tên riêng cho Dị Nhân) thuộc lore — xem LORE-3.

**Khung cấu trúc RIÊNG đề xuất cho 4 path (PLACEHOLDER số lượng — founder tự chỉnh, xem ASSUMP-2):**

| Path (placeholder) | Mô hình ladder | # đại cảnh giới (PLACEHOLDER) | Chia tầng | Ghi chú nhịp tăng trưởng |
|---|---|---|---|---|
| **Luyện Khí** (`LK-Mốc k`) | Ladder tu tiên cổ điển | ~24 (4/Giới × 6 Giới R1–24, Bản Nguyên R25+ mở rộng) | 9 tầng chuẩn + sâu→36 | Baseline chuẩn; exp curve "gốc" — các path khác so chiếu về đây |
| **Luyện Thể** (`LT-Mốc k`) | Ladder "ít cảnh giới nhưng dày" | ~10–12 (ít hơn) | **nhiều tầng/cảnh giới hơn** (vd 12 tầng chuẩn) + sâu | Mỗi đại cảnh giới "nặng" hơn → cảm giác tôi luyện chậm, chắc; exp/tầng cao hơn nhưng ít mốc đại hơn |
| **Ma Pháp** (`MP-Rank k`) | **Cơ chế "cấp độ pháp thuật"** riêng | ~16 Rank | Có thể KHÔNG dùng 9-tầng, thay bằng "tier pháp thuật" | Có thể tách trục "cấp pháp sư" + "nhánh nguyên tố"; exp curve riêng — **cần lore + combat đồng thiết kế trục phụ** |
| **Dị Nhân** (`DN-Mốc k`) | Ladder "nhảy bậc huyết mạch" | ~8–10 (ít mốc, mỗi mốc là 1 bước đột biến lớn) | Ít tầng, mỗi mốc mở 1 cơ chế đặc biệt | Nhịp "giật cấp" (ít mốc nhưng mỗi mốc là sự kiện lớn); exp curve dốc-bậc thang |

> **TO ĐẬM — các số "#đại cảnh giới" ở trên là PLACEHOLDER, KHÔNG phải quyết định cuối.** Founder sẽ tự
> chỉnh số lượng từng path/từng Giới sau. Công thức exp (mục Công thức Tăng trưởng) đã viết tổng quát theo
> biến `R` nên **đổi số lượng không phá công thức**. Việc thiết kế chi tiết exp curve cho từng path sẽ làm
> **tuần tự theo thứ tự build** (Luyện Khí trước — xem Roadmap).

### Khi nào path xuất hiện (gắn vào Đa Giới & pacing)

- **Luyện Khí + Luyện Thể:** có từ đầu game (Tu Chân Giới) — 2 path "nền tảng", dễ hiểu cho người mới.
  **Luyện Khí là path được BUILD TRƯỚC NHẤT** (xem Roadmap) để test core loop.
- **Ma Pháp + Dị Nhân:** **mở khoá từ Linh Giới trở lên** (đúng gợi ý founder). Lợi ích pacing: mỗi lần
  lên Giới mới không chỉ có map mới mà còn có **kiểu chơi mới** → lý do tường thuật mạnh để tiến lên, chống
  nhàm chán ở trung–hậu game.
- **Multi-path ĐỒNG THỜI trên 1 nhân vật (founder chốt PATH-3, 2026-11-28):** **KHÔNG** phải chọn 1 path
  cố định kiểu class. Một nhân vật có thể **vừa tu Luyện Khí, vừa Luyện Thể, vừa học Ma Pháp, vừa mang Dị
  Nhân bloodline cùng lúc** — mỗi path tiến triển **độc lập** theo ladder/exp curve riêng của nó. Người
  chơi nuôi song song nhiều ladder, không phải "1 lần chọn rồi thôi".
  - **Lưu ý không mâu thuẫn Roadmap:** Roadmap build tuần tự (Luyện Khí trước) là thứ tự **IMPLEMENTATION**;
    PATH-3 là **tầm nhìn thiết kế cuối** (khi đủ 4 path, người chơi nuôi song song). Giai đoạn đầu chỉ có
    Luyện Khí nên thực tế vẫn là "1 path"; multi-path thành hiện thực dần khi mở thêm path.

### Hệ quả của multi-path đồng thời (cần agent khác xử lý — KHÔNG tự quyết)

- **Combat — "sức mạnh tổng" là TỔ HỢP nhiều path (CB-8):** sức mạnh combat của nhân vật giờ **không còn là
  1 giá trị đơn từ 1 ladder**, mà là tổ hợp của tất cả path đang nuôi (Luyện Khí + Luyện Thể + Ma Pháp + Dị
  Nhân, mỗi path ở cảnh giới riêng). Cách **cộng gộp/tương tác stat giữa các path** (cộng thẳng? trọng số?
  có synergy/diminishing khi dàn đều nhiều path?) **thuộc `combat-designer`** — thiết kế khi các path được
  build. Tôi chỉ định nghĩa "mỗi path có tiến độ cảnh giới độc lập làm input".
- **Economy — nhân rộng tài nguyên theo path (ECON-7):** mỗi path đang mở cần **dòng tài nguyên đột phá
  độc lập** (không chỉ Luyện Khí). `game-economy-designer` cần nhân rộng mô hình tài nguyên cho từng path
  + cân tốc độ tích luỹ khi người chơi chia nguồn lực cho nhiều path.
- **Rủi ro pacing — multi-path làm progression NHANH hơn dự kiến (đề xuất mở, cần founder/combat xác nhận):**
  nếu mọi path đều chạy tốc độ idle đầy đủ cùng lúc, nhân vật "cày" nhiều path song song sẽ mạnh nhanh hơn
  nhiều so với giả định 1-path của các bảng pacing hiện tại (core arc ~2–3 tháng). **Đề xuất cơ chế giới
  hạn (OPEN — chưa chốt):**
  - *(a)* chỉ **path "tu luyện chính"** đang chọn chạy tốc độ idle đầy đủ; các path phụ chạy ở **tỉ lệ giảm**
    (vd ×0.25–0.5) khi offline → vẫn tiến nhưng không "x4 tốc độ tổng"; hoặc
  - *(b)* cần **unlock slot path** (mở dần số path được nuôi đồng thời theo mốc Giới); hoặc
  - *(c)* chia sẻ một "bể tu luyện" chung mà người chơi phân bổ % cho các path.
  > **ĐÂY LÀ ĐỀ XUẤT MỞ, KHÔNG TỰ QUYẾT.** Cần founder + `combat-designer` xác nhận khẩu vị. Khi chốt sẽ
  > ảnh hưởng trực tiếp các bảng pacing/SIM (phải re-sim với giả định multi-path). Ghi nhận để không bị
  > bỏ sót khi build path thứ 2.

---

## Hệ thống Cảnh giới

### Cấu trúc THAM SỐ HÓA (data-driven) — founder tự chỉnh số lượng (ASSUMP-2, 2026-11-28)

> **Founder KHÔNG chốt số 16, muốn tự chỉnh sau.** Hệ thống cảnh giới được thiết kế **data-driven**: "số
> đại cảnh giới của mỗi Giới" là một **biến cấu hình độc lập**, chỉnh được mà không phá công thức tổng.
> Vì đã chốt **Model B** (mỗi path một ladder riêng), bảng này còn được **lặp cho từng path** với số lượng
> riêng. Công thức exp/cost (mục Công thức Tăng trưởng) viết tổng quát theo biến `R` (cảnh giới toàn cục
> TRONG MỘT path), **không phụ thuộc cứng việc Giới nào có đúng bao nhiêu mốc**.

**Tham số cấu hình (data-driven):**

```
config theo (path, Giới):
  N[path][g]  = số đại cảnh giới của path `path` nằm trong Giới `g`   // biến founder chỉnh
  T_chuẩn[path] = số tầng chuẩn/đại cảnh giới (mặc định 9; Luyện Thể có thể 12; Ma Pháp có thể khác)
  T_max[path]   = trần tầng sâu (mặc định 36)

R_global(path, g, i) = (Σ_{g'<g} N[path][g']) + i   // cảnh giới toàn cục thứ R trong ladder của path
R_total(path) = Σ_g N[path][g]                       // tổng số đại cảnh giới của path (trừ Hỗn Độn mở rộng)
```

- **Cổng phi thăng rơi tại ranh giới Giới** — tức sau đại cảnh giới cuối của mỗi Giới (`R = Σ_{g'≤g} N`),
  bất kể N bằng bao nhiêu. Đây là điểm khiến "đổi số lượng không phá cấu trúc phi thăng".
- Trong mỗi tiểu cảnh giới có **thanh exp liên tục** — người chơi luôn thấy % nhích lên, không "đứng hình".
- Tổng số mốc đột phá chính của 1 path `= R_total(path) × T_chuẩn[path]` (tính tự động theo config). Đây
  là "xương sống pacing" của path đó; mọi nội dung khác neo theo mốc cảnh giới/Giới.

**Bảng MẶC ĐỊNH tạm — ⚠️ PLACEHOLDER, KHÔNG PHẢI QUYẾT ĐỊNH CUỐI ⚠️** (dưới đây minh hoạ cho path
**Luyện Khí**, path build trước nhất; mặc định gợi ý **4 đại cảnh giới/Giới** làm điểm xuất phát).
**Cập nhật 2026-11-28: thêm 3 Giới (Phàm / Hồng Mông / Bản Nguyên) → tổng 8 Giới.**

| Giới | `N[LK][g]` (PLACEHOLDER) | R toàn cục | Vai trò pacing |
|---|---|---|---|
| **Phàm Giới** (g=0, *pre-cultivation*) | — (KHÔNG tính vào ladder; 1–2 nhịp onboarding "R0") | **R0** | Tutorial/onboarding: nhân vật còn người thường, TRƯỚC Luyện Khí t1; chưa có đột phá cảnh giới thật |
| **Tu Chân Giới** (g=1) | 4 | R1–R4 | Onboarding tu luyện → cổng phi thăng 1 tại R4 |
| **Linh Giới** (g=2) | 4 | R5–R8 | Bản lề early→mid; **mở path Ma Pháp + Dị Nhân**; cổng phi thăng 2 tại R8 (hết core arc) |
| **Tiên Giới** (g=3) | 4 | R9–R12 | Late-game; cổng phi thăng 3 tại R12 |
| **Thần Giới** (g=4) | 4 | R13–R16 | Endgame tier đầu; cổng phi thăng 4 tại R16 |
| **Hỗn Độn Giới** (g=5) | 4 (**CHỐT khoảng** thay vì "mở vô hạn") | R17–R20 | Endgame sâu; cổng phi thăng 5 tại R20 |
| **Hồng Mông Giới** (g=6) | 4 | R21–R24 | Endgame tối hậu; cổng phi thăng 6 tại R24 |
| **Bản Nguyên Giới** (g=7) | mở rộng (vd 4+) | **R25+** | **Live frontier MỚI** — luôn "chưa đóng", thêm theo update (thay vai trò trước đây của Hỗn Độn) |

> **TO ĐẬM:** các số `N[LK][g] = 4` ở trên là **placeholder để test cấu trúc**, founder sẽ tự chỉnh từng
> Giới (vd Tu Chân 3, Linh 4, Tiên 5…) và **mỗi path có bảng riêng** (Luyện Thể ít đại cảnh giới hơn, v.v.).
> Tên chính thức & ý nghĩa lore của cả 8 Giới (gồm 3 Giới mới) thuộc lore (LORE-2). Ở tầng progression ta
> chỉ cần biết **R toàn cục & vị trí cổng phi thăng**, không cần tên.

> **Về Phàm Giới — đề xuất & lý do (R0, KHÔNG phải một đại cảnh giới của path):** nhân vật ở Phàm Giới còn
> là **người thường chưa tu luyện**, nên KHÔNG tính vào 16 cảnh giới Luyện Khí hiện có. Tôi đề xuất coi Phàm
> Giới là **giai đoạn "R0" onboarding** (1–2 nhịp kịch bản: nhận công pháp/khai mở linh căn) dẫn vào **đột
> phá đầu tiên = vào Luyện Khí tầng 1 (R1)**. Lý do: (a) giữ `R` của ladder path bắt đầu sạch từ R1 (không
> phải đánh số âm/0 trong công thức exp — công thức vẫn chạy từ R1); (b) Phàm Giới làm **map tutorial** dạy
> core loop trước khi người chơi "chính thức tu tiên"; (c) "khai mở linh căn/bước vào tu luyện" là một
> **cao trào onboarding tự nhiên** (micro độ kiếp đầu tiên nhẹ, tỉ lệ 100%, không rủi ro). Nếu founder muốn
> Phàm Giới có ladder tu luyện thật (vd "Luyện Thể phàm nhân"), có thể nâng R0 thành 1–3 cảnh giới thật —
> đánh dấu là tuỳ chọn mở, chưa chốt.

> **Repurpose "Độ Kiếp":** bản gốc có đại cảnh giới tên "Độ Kiếp". Do bỏ prestige, **"độ kiếp" trở thành
> TÊN/KHÁI NIỆM của cổng phi thăng giữa các Giới** (nghi thức vượt kiếp để sang Giới mới), không còn là 1
> đại cảnh giới riêng. Tên chính thức & khung tường thuật do lore quyết (LORE-1, LORE-2).

### Tại sao cấu trúc này (data-driven + chia theo Giới)?

- **Chia số đại cảnh giới theo Giới, có thể khác nhau:** cho mỗi Giới một nhịp "N cột mốc lớn + 1 cổng phi
  thăng" dễ đọc, dễ cân bằng, dễ lặp khuôn khi thêm Giới/điều chỉnh — mà không ràng buộc cứng con số.
- **Tầng chuẩn mặc định 9** (cấu hình được theo path): con số "9" mang màu huyền học Á Đông (cửu trùng),
  tạo mật độ reward dày, VÀ là **mốc chuẩn** để lớp cơ chế tầng sâu/cực cảnh (10→`T_max`) bám vào. Path như
  Luyện Thể có thể đặt `T_chuẩn=12` để "dày" hơn; Ma Pháp có thể dùng mô hình tầng khác.
- **Hỗn Độn Giới mở rộng vô hạn:** là "van xả nội dung" thay cho prestige — nơi đổ content update dài hạn
  mà không cần reset người chơi (xem Pacing → retention qua world-gating).

### Điều kiện & nghi thức đột phá

| Loại đột phá | Điều kiện | Tỉ lệ thành công | Hậu quả thất bại |
|---|---|---|---|
| **Tiểu cảnh giới** (tầng 1→2…8→9) | Đủ exp tầng | 100% | Không có (chỉ cần đủ exp) |
| **Tầng sâu** (tầng 9→10…35→36) | Đủ exp tầng sâu (tuỳ chọn, không bắt buộc) | 100% để LÊN tầng; rủi ro nằm ở lúc đột phá đại cảnh giới | Không có khi lên tầng; rủi ro dồn vào nghi thức đột phá cuối (xem Tầng sâu/Cực cảnh) |
| **Đại cảnh giới** (từ tầng ≥9 → cảnh giới kế) | Đủ exp + tài nguyên đột phá | `< 100%`, giảm dần theo cảnh giới cao VÀ theo độ sâu tích luỹ | **Tẩu hoả nhập ma** (hậu quả 2 phần): **(1)** mất một phần exp (baseline **−20% exp tầng hiện tại**, KHÔNG rớt cảnh giới); **(2)** **hao một phần tài nguyên đột phá đang tích luỹ** ("linh nguyên tán loạn") — **% do `game-economy-designer` sở hữu** (hiện đề xuất 30%, `docs/economy/resources.md` 2.4); GDD chỉ xác nhận CƠ CHẾ này tồn tại, không tự đổi con số. Nếu tích luỹ sâu, phạt nặng hơn (xem bên dưới) |
| **Cổng phi thăng** (trần Giới → Giới kế: CG4→5, 8→9, 12→13, 16→17) | Đủ đột phá đại cảnh giới cuối của Giới + điều kiện mở Giới | nghi thức nặng, tỉ lệ thấp hơn đột phá thường (đề xuất −10 điểm %) | Tẩu hoả nhập ma "nặng" (phạt exp lớn hơn + hao tài nguyên đột phá như đột phá thường, KHÔNG rớt cảnh giới/Giới); là cao trào lớn nhất của nhịp dài hạn |

**Thiết kế rủi ro (tẩu hoả nhập ma) — đúng tinh thần tu tiên, tránh làm người chơi F2P ức chế:**
- Rủi ro CHỈ áp dụng ở ranh giới đại cảnh giới (không áp ở tầng nhỏ) → giữ nhịp micro mượt, chỉ tạo drama
  ở cột mốc lớn.
- Thất bại **không bao giờ rớt cảnh giới** (anti-rage-quit cho mobile F2P). Hậu quả = phạt một phần exp
  tầng hiện tại **+ hao một phần tài nguyên đột phá đang tích luỹ** (sink kinh tế do economy sở hữu).
  → Vẫn đúng tinh thần anti-rage-quit: cả hai đều **hồi lại bằng tu luyện idle trong vài giờ** (back-of-
  envelope: refill exp ~0.035× thời-gian-cảnh-giới, refill 30% ĐP ~0.21× — ĐP là ràng buộc nặng hơn nhưng
  vẫn chỉ "lùi vài giờ", KHÔNG rớt cảnh giới, KHÔNG mất tiến độ nền), và có **Hộ Đạo Phù** (ECON-2) làm van
  an toàn (hoàn ĐP + vô hiệu phạt exp khi dùng).
  > **Lưu ý thiết kế (để không vá sai về sau):** vì ĐP-sink nặng ~6× exp-penalty về thời gian hồi, **ĐP mới
  > là lớp phạt chủ đạo**, exp-penalty gần như tượng trưng. KHÔNG inflate thêm % exp-penalty với giả định
  > "nó là đòn bẩy chính" — nếu cần siết/nới độ đau thất bại, chỉnh qua ĐP-sink (economy) hoặc P_success,
  > không chồng thêm exp.
  > **Guardrail pacing (cần SIM-3 xác nhận trước khi lock):** tổng "thuế thất bại" (exp + ĐP) qua core arc
  > (CG1→CG8) phải nằm trong ngân sách pacing — đề xuất trần ≤ ~15–20% tổng thời-gian core-arc, khớp mục
  > tiêu "≤3–4 lần fail/core arc". Nếu SIM vượt trần → economy giảm % ĐP-sink hoặc tăng drop Hộ Đạo Phù
  > (domain economy), KHÔNG giảm bằng cách bỏ cơ chế.
- Đề xuất đường cong tỉ lệ thành công cơ bản (illustrative, cần playtest):
  `P_success(R) = clamp(0.95 − 0.05 × (R − 1), 0.55, 0.95)` với R là chỉ số đại cảnh giới (1–10).
  → Cảnh giới 1: 95%, cảnh giới 5: 75%, cảnh giới 10: 55% (trần dưới).
- **Giả định cần economy xác nhận (ECON-2):** có cho phép vật phẩm "bảo mệnh/hộ đạo" tăng tỉ lệ thành công
  hoặc chống phạt exp không — nếu có, đó là món tạo giá trị tiêu tài nguyên, thuộc domain economy. Tôi chỉ
  định nghĩa "có một slot cơ chế tăng tỉ lệ", không định giá.

### Tầng sâu / Cực cảnh (trì hoãn đột phá — "hậu phát tiên chí")

> **Cơ chế mới (founder 2026-11-28):** tại đỉnh một đại cảnh giới (tầng 9 — mốc chuẩn đủ điều kiện đột phá),
> người chơi CÓ THỂ chọn **chưa đột phá** mà tiếp tục tu luyện sâu hơn (tầng 10, 11… tối đa **36 = cực
> cảnh**). Càng tích luỹ sâu, khi đột phá đại cảnh giới **thưởng tăng trưởng càng lớn**, NHƯNG **rủi ro
> tẩu hoả càng cao** → đánh đổi risk/reward thật, không phải lợi vô hạn.

**Ba trục của cơ chế (illustrative — cần simulation trước khi lock):**

Đặt `e = d − 9` là **số tầng vượt chuẩn** (d = tầng hiện tại, 9…`T_max` ⇒ e = 0…`T_max−9`; ví dụ mặc định
`T_max=36 ⇒ e ∈ [0,27]`).

1. **Chi phí (self-balancing):** exp mỗi tầng sâu tiếp tục dùng công thức `EXP_cần(R,t)` kéo dài t > 9 (xem
   mục Công thức). Vì hệ số tầng `(1 + k(t−1))` tăng đều, tầng 36 đắt `1 + 0.35×35 = 13.25×` Base(R) ⇒ leo
   tới cực cảnh là **khoản đầu tư thời gian idle rất lớn**. Đây chính là "giá" của việc trì hoãn.

2. **Thưởng tăng trưởng — MÔ HÌNH CƠ DUYÊN (founder quyết ASSUMP-4, 2026-11-28):**

   > **Founder từ chối công thức bonus CỐ ĐỊNH (tất định) cũ.** Nguyên văn: *"Không cần cân bằng, hệ số
   > phát triển thuộc tính sẽ do cơ duyên, cấp độ/tầng giới hạn đạt đến trước khi đột phá đại cảnh giới
   > quyết định."* Đây là **thay đổi cơ chế**, không phải chỉnh số.

   Ý tưởng cốt lõi: **tầng sâu quyết định RANGE (biên trên/dưới) của bonus; "Cơ Duyên" quyết định điểm rơi
   THỰC TẾ trong range đó khi đột phá.** Tích luỹ sâu vẫn tốt hơn (range cao hơn), nhưng outcome không còn
   là một con số tất định — có biên độ ngẫu nhiên đúng tinh thần tu tiên (cơ duyên, kỳ ngộ, thiên phú).

   ```
   Potential_range(e) = [ Min(e),  Max(e) ]            // tầng sâu e quyết định BIÊN
     Max(e) = Bonus_max × (e / e_max)^0.8              // biên TRÊN: dùng lại đường cong diminishing cũ
     Min(e) = floor_ratio × Max(e)                     // biên DƯỚI (sàn đảm bảo "tích sâu vẫn có đáy")

   ActualBonus = Min(e) + CoDuyen_roll × ( Max(e) − Min(e) )     // điểm rơi thực tế trong range
     CoDuyen_roll ∈ [0, 1]                             // vận số: random, có thể chịu ảnh hưởng tài nguyên "Cơ Duyên"
   ```

   Đề xuất illustrative: `Bonus_max = 120%` (biên trên tuyệt đối ở cực cảnh), `e_max = T_max−9 = 27`,
   `floor_ratio = 0.4` (sàn = 40% biên trên ⇒ tích sâu luôn có "đáy" không tệ, nhưng trần cần may mắn).

   - **`CoDuyen_roll`** có thể là **random thuần [0,1]**, hoặc **chịu ảnh hưởng bởi một tài nguyên/stat ẩn
     "Cơ Duyên"** tích luỹ qua thí luyện/kỳ ngộ (kéo kỳ vọng roll lên cao). **PLACEHOLDER — cần
     `game-economy-designer` định nghĩa** "Cơ Duyên" là tài nguyên gì (farm/mua được hay random thuần,
     công bằng hay không) — xem ECON-6. Tôi chỉ định nghĩa **cấu trúc range + vị trí của roll**, không định
     nghĩa nguồn/giá của Cơ Duyên.
   - Bonus (dù rơi ở đâu trong range) quy ra **stat combat** nào vẫn **thuộc `combat-designer` — CB-7**.

3. **Rủi ro (accelerating — convex) — GIỮ NGUYÊN:** founder xác nhận vẫn giữ risk (tẩu hoả) khi tầng quá
   sâu; chỉ outcome TÍCH CỰC mới đổi sang mô hình ngẫu nhiên. Rủi ro tẩu hoả cộng thêm theo độ sâu:
   `P_fail(R,d) = P_fail_base(R) + ΔRisk(e)`, với `ΔRisk(e) = 50% × (e/e_max)^1.5` (cộng tối đa +50 điểm %).

**Nhánh rủi ro cao — "Nghịch Thiên Tích Luỹ" (PLACEHOLDER, lore đặt tên — LORE-3):**
- Baseline (tầng 9): thất bại = tẩu hoả nhập ma nhẹ (−20% exp tầng + hao ĐP theo % economy, giữ nguyên
  tầng & cảnh giới).
- Tích luỹ sâu (tầng > 9): nếu thất bại, **phạt nặng hơn** — ngoài phạt exp lớn hơn + hao ĐP (cùng cơ chế
  ĐP-sink, áp dụng NHẤT QUÁN ở mọi lần đột phá, không có trường hợp đặc biệt), **mất phần tích luỹ sâu**
  (rớt về quanh tầng 9, mất tiềm năng đã gom), NHƯNG **vẫn KHÔNG rớt đại cảnh giới** (giữ nguyên tắc
  anti-rage-quit). Tức người chơi đánh bạc phần "vượt chuẩn", không đánh bạc phần tiến độ nền.
  > **Ranh giới domain:** độ đau ở nhánh Nghịch Thiên là phạt kép CÓ CHỦ ĐÍCH (mất tích luỹ sâu + exp +
  > ĐP) vì tầng sâu là canh bạc **opt-in**, không ép buộc — người chơi tự chọn rủi ro cao để đổi range
  > bonus cao. Chấp nhận "đau" hơn ở đây là đúng thiết kế (KHÁC baseline bắt buộc). Economy giữ quyền chỉnh
  > % ĐP-sink; progression chỉ khẳng định: ở nhánh opt-in này, phạt kép là hợp lệ và KHÔNG vi phạm
  > anti-rage-quit (vẫn không rớt đại cảnh giới/Giới). SIM-4 kiểm phân phối outcome để chắc đây là "canh
  > bạc bõ công" chứ không phải "bẫy".
- Tầng `T_max` (mặc định 36) là **trần cứng**: không tích thêm được; người chơi buộc phải đột phá (ở mức
  rủi ro đỉnh) — tạo cao trào "được ăn cả ngã về không" đúng tinh thần cực cảnh.

**Bảng ví dụ (illustrative, realm R=5 với `P_fail_base(5)=25%`, `floor_ratio=0.4`):**

| Mốc | d (tầng) | e | Range bonus `[Min, Max]` | ActualBonus theo Cơ Duyên | ΔRisk | P_fail tổng (R=5) | Hậu quả nếu fail |
|---|---|---|---|---|---|---|---|
| Chuẩn | 9 | 0 | [0%, 0%] | +0% (không có tầng sâu) | +0% | 25% | Tẩu hoả nhẹ (−20% exp tầng) |
| Nông | 15 | 6 | [14%, 36%] | roll trong 14–36% | +5% | 30% | Nghịch thiên nhẹ (mất phần vượt chuẩn) |
| Sâu | 24 | 15 | [30%, 75%] | roll trong 30–75% | +21% | 46% | Nghịch thiên (rớt ~tầng 9, mất tiềm năng) |
| Cực cảnh | 36 | 27 | [48%, 120%] | roll trong 48–120% | +50% | 75% | Nghịch thiên nặng (mất toàn bộ tích luỹ sâu) |

> **Diễn giải (với mô hình Cơ Duyên):** founder đã nói **"không cần cân bằng chặt"** — nên đây KHÔNG còn là
> bài toán tối ưu tất định. Tầng sâu nâng cả sàn lẫn trần của range (tích sâu luôn tốt hơn về kỳ vọng),
> nhưng điểm rơi cụ thể do Cơ Duyên/vận số → hai người cùng lên cực cảnh có thể nhận bonus khác nhau, tạo
> câu chuyện "kỳ ngộ" đúng chất tu tiên. **Cực cảnh (36)** vẫn là nước đi liều (rủi ro tẩu hoả đỉnh 75%),
> hợp người hardcore hoặc có hộ đạo (ECON-2). **SIM-4** nay chuyển mục tiêu: không còn tìm "sweet spot tất
> định" mà **kiểm phân phối outcome** (variance do Cơ Duyên có tạo cảm giác tích sâu "bõ công" hay quá hên-xui),
> trước khi lock `Bonus_max`, `floor_ratio`, `ΔRisk`.

---

## Hệ thống Đa Giới (World Tiers)

> **Quyết định founder (2026-11-28):** thế giới chia thành nhiều **Giới** (map/vùng lớn), mỗi Giới mở khoá
> theo khoảng cảnh giới. **Thay thế hoàn toàn Chuyển sinh/Độ Kiếp (prestige)** — founder đã từ chối prestige.
> Việc **đặt tên chính thức các Giới thuộc `xianxia-narrative-writer`** (LORE-2); dưới đây chỉ là **cấu trúc
> gameplay**.

### Tham khảo pattern (lấy tinh thần, KHÔNG copy tên/cốt truyện có bản quyền)

Khảo sát cách tiểu thuyết tu tiên/huyền huyễn phân tầng thế giới (Phàm Nhân Tu Tiên, Tiên Nghịch, I Am
Supreme/Ngã Dục Phong Thiên — nguồn ở cuối trả lời): pattern chung là **3–5 lớp thế giới xếp chồng**
(hạ/phàm giới → linh giới → tiên giới → thần giới → hỗn độn/thượng cổ), mỗi lớp **chỉ tiếp cận được khi tu
vi đạt ngưỡng** và việc "phi thăng" lên lớp trên là **sự kiện lớn** (thường kèm độ kiếp). Ta áp dụng
**tinh thần** đó: Giới = lớp thế giới gắn ngưỡng cảnh giới, phi thăng = cổng sự kiện. Không mượn tên riêng.

### Cấu trúc 8 Giới (cập nhật 2026-11-28 — thêm Phàm / Hồng Mông / Bản Nguyên)

> **Thay đổi:** founder thêm 3 Giới → **tổng 8 Giới**. **Phàm Giới** chèn TRƯỚC Tu Chân (pre-cultivation,
> R0). **Hỗn Độn Giới** từ "mở vô hạn" được **CHỐT khoảng R17–R20**. **Hồng Mông Giới** (R21–24) và **Bản
> Nguyên Giới** (R25+) nối tiếp — **Bản Nguyên là frontier mở vô hạn MỚI** (thay vai trò trước của Hỗn Độn).
> Mọi khoảng R đều là **placeholder data-driven** (`N[path][g]`), chỉnh được. Tên/ý nghĩa lore do lore (LORE-2).

| # | Giới (PLACEHOLDER) | Khoảng cảnh giới (R, Luyện Khí) | Vai trò gameplay / nội dung đi kèm |
|---|---|---|---|
| 0 | **Phàm Giới** (*pre-cultivation*) | **R0** (ngoài ladder path) | **Map tutorial/onboarding**: người thường chưa tu luyện; dạy core loop; kết thúc bằng "khai mở linh căn" → vào R1 |
| 1 | **Tu Chân Giới** | R1–R4 | Map khởi đầu tu luyện; path **Luyện Khí + Luyện Thể**; thí luyện/quái cơ bản |
| 2 | **Linh Giới** | R5–R8 | Map 2; **mở path Ma Pháp + Dị Nhân**; thí luyện trung cấp |
| 3 | **Tiên Giới** | R9–R12 | Map 3; thí luyện/quái cao cấp; cơ chế nội dung mới |
| 4 | **Thần Giới** | R13–R16 | Map 4; endgame content tier đầu |
| 5 | **Hỗn Độn Giới** | **R17–R20** (CHỐT khoảng) | Map 5; endgame sâu; hết là "mở vô hạn" |
| 6 | **Hồng Mông Giới** | **R21–R24** | Map 6; endgame tối hậu |
| 7 | **Bản Nguyên Giới** | **R25+** | **Live frontier MỚI — luôn mở rộng theo update**, "còn nữa" (thay Hỗn Độn) |

> **Ghi chú cấu trúc:** số đại cảnh giới mỗi Giới (mặc định 4) và điểm khởi đầu từng Giới đều là
> **placeholder data-driven** — đổi `N[path][g]` thì các khoảng R tự dịch, không phá công thức/cổng phi
> thăng. Phàm Giới = R0 ngoài ladder (xem lý do ở mục Hệ thống Cảnh giới). Tên/thứ tự chốt do lore (LORE-2).

### Điều kiện & cổng mở khoá Giới (progression định nghĩa)

- **Gate theo cảnh giới (cứng):** mỗi Giới chỉ **mở khoá & dùng được** khi nhân vật nằm trong khoảng cảnh
  giới của Giới đó. Xuống Giới dưới vẫn truy cập được (backtrack cho farm/thí luyện cũ); **không vào được
  Giới trên khi chưa đủ cảnh giới**.
- **Cổng phi thăng:** ranh giới giữa 2 Giới là **nghi thức phi thăng** (dùng lại khái niệm "độ kiếp") —
  đột phá nặng, rủi ro cao hơn thường (xem bảng nghi thức đột phá). Với 8 Giới, có **6 cổng phi thăng**
  (placeholder theo khoảng mặc định): **R4→5, R8→9, R12→13, R16→17, R20→21, R24→25**. Đây là cao trào lớn
  nhất của nhịp dài hạn, đóng vai trò "điểm renewal" mà prestige từng đảm nhận. *(Ngoài ra, chuyển
  Phàm Giới→Tu Chân = "khai mở linh căn" R0→R1: một cổng onboarding NHẸ, tỉ lệ 100%, không rủi ro — không
  tính là cổng phi thăng thật.)*
- **Mỗi Giới = 1 nấc tăng tốc tu luyện (Giới-boost):** khi phi thăng, `Rate_online` nhận 1 cú nhảy bội số
  (đề xuất ×2 mỗi Giới) — tạo cảm giác "sang thế giới mới tu nhanh hẳn", đồng thời **chống wall** ở các
  Giới cao (xem Công thức → điều chỉnh đa Giới). Với ladder dài hơn (tới R24+), Giới-boost càng quan trọng
  để các Giới 6–7 không thành wall dốc đứng — **phải re-sim** (SIM-1/SIM-2) cho dải R mở rộng.
- **Path mới gắn Giới:** Ma Pháp + Dị Nhân mở từ Linh Giới (Giới 2). Có thể dành thêm path/ cơ chế đặc thù
  cho Giới cao hơn (mở ở Tiên/Thần Giới) như công cụ kéo giãn pacing endgame — **đề xuất, cần founder +
  combat xác nhận** (PATH-2).

### Retention: world-gating là cơ chế CHÍNH (founder chốt ASSUMP-3, 2026-11-28)

> **Đã chốt — không còn là câu hỏi mở.** Founder xác nhận cơ chế retention chính của game là **bản thân việc
> "Giới mới mở khi đạt cảnh giới tương ứng"**. Nguyên văn: *"Tu luyện đến cảnh giới nào thì sẽ có map được
> mở cho cấp tiếp theo"* — và điều này là **đủ** cho bản đầu. Founder KHÔNG muốn thêm season/leaderboard/
> đạo tâm phức tạp ở giai đoạn này.

**Cơ chế retention chính (locked cho bản đầu):**
- Vòng lặp dài hạn = **tu luyện → đạt mốc cảnh giới → phi thăng → mở Giới mới (map + nội dung + kiểu chơi
  mới + nấc tăng tốc tu luyện)**. Mỗi Giới là một "arc" có cảm giác đổi mới, đóng vai trò renewal mà
  prestige từng giữ — **không reset tiến độ**.
- **Hỗn Độn Giới "luôn mở" là van xả dài hạn:** Giới cao nhất không bao giờ "đóng"; mỗi content update đẩy
  thêm vài đại cảnh giới + map + thí luyện mới. Người chơi đầu bảng luôn có "tầng kế" để leo. **Đây là
  thành phần cốt lõi của retention world-gating, không phải tuỳ chọn.** (Chi phí vận hành: cần cadence ra
  nội dung đều đặn — vẫn là rủi ro cần quản lý, xem ghi chú dưới.)

**Ý tưởng mở rộng TƯƠNG LAI (TUỲ CHỌN — KHÔNG cần ở bản đầu, hạ cấp theo ASSUMP-3):**
Các phương án dưới đây trước đây được đặt là "cần founder chốt". Nay founder đã chốt world-gating là đủ,
nên chúng **chuyển thành ý tưởng dự phòng cho tương lai**, chỉ cân nhắc nếu dữ liệu endgame sau này cho thấy
world-gating một mình chưa đủ giữ chân người chơi đầu bảng:
1. *(tương lai)* Nội dung lặp theo **mùa (season)** / raid Giới theo mục tiêu tuần.
2. *(tương lai)* **Bảng xếp hạng** theo Giới/cảnh giới cao nhất đạt được.
3. *(tương lai)* Meta ngang nhẹ "đạo tâm/di sản" — buff vĩnh viễn toàn account, không reset.

> **Rủi ro còn lại cần theo dõi (không chặn bản đầu):** world-gating phụ thuộc **cadence ra Giới/nội dung
> mới** của Hỗn Độn Giới. Nếu nội dung ra chậm hơn tốc độ người chơi đầu bảng tiêu thụ, họ sẽ chạm trần tạm
> thời. Đây là rủi ro **vận hành/live-ops**, không phải lỗ hổng thiết kế — ghi nhận để team lên kế hoạch
> content pipeline, chưa cần giải quyết bằng cơ chế ở bản đầu.

---

## Công thức Tăng trưởng

> Tất cả số dưới đây là **illustrative** để kiểm tra hình dạng đường cong. Đơn vị exp là trừu tượng (sẽ
> chuẩn hoá khi có mô phỏng). Biến dùng chung:
> - `R` = chỉ số đại cảnh giới TOÀN CỤC **trong một path** (1…`R_total(path)`, data-driven theo config
>   `N[path][g]`; + Hỗn Độn Giới mở rộng ở cuối). **Không còn hard-code 1…16** — xem Hệ thống Cảnh giới
>   (ASSUMP-2). *Lịch sử: 1…10 (bản gốc) → 1…16 (vòng 1) → data-driven (vòng 2).*
> - `t` = chỉ số tầng trong cảnh giới, **1…`T_chuẩn[path]` (mặc định 9) chuẩn, kéo dài tới `T_max[path]`
>   (mặc định 36) nếu tích luỹ tầng sâu/cực cảnh.**
>
> **MỖI PATH CÓ BỘ HỆ SỐ RIÊNG (Model B):** vì founder chốt Model B, các hệ số `B0, M, k` (exp),
> `Rate0, S` (tốc độ), `C0, D` (chi phí) là **riêng cho từng path**. Bộ số minh hoạ dưới đây là cho path
> **Luyện Khí** (baseline, build trước nhất); 3 path còn lại sẽ có bộ hệ số riêng, thiết kế tuần tự theo
> Roadmap. Công thức (dạng hàm) dùng chung, chỉ **tham số khác nhau** → vẫn tái sử dụng được khung simulation.
>
> **CẢNH BÁO re-sim (quan trọng):** các bảng ví dụ dưới đây viết cho ladder 10 cảnh giới GỐC. Với ladder
> data-driven dài hơn (vd ~16+ cho Luyện Khí), **phải chạy lại simulation** — giữ nguyên `M = 3.2`,
> `S = 2.6` qua 16–20 cảnh giới khiến thời gian/tầng tăng `1.23^(R−1)` (tới ~40–60× ở cảnh giới cuối) →
> **quá dốc nếu không có Giới-boost**. Xem "Điều chỉnh cho Đa Giới" bên dưới. KHÔNG lock hệ số trước SIM-1
> bản mở rộng, và phải re-sim RIÊNG cho từng path khi path đó được build.

### 1. EXP curve (exp cần để đột phá mỗi tầng)

Dùng mô hình **2 tầng**: nhân bậc theo đại cảnh giới × tăng nhẹ tuyến tính theo tầng. Lý do: exp thuần mũ
trên 90 mốc sẽ bùng nổ vô nghĩa; tách "bước nhảy lớn giữa các cảnh giới" khỏi "tăng mượt trong cảnh giới"
giúp cân bằng dễ và đọc dễ.

```
EXP_cần(R, t) = Base(R) × (1 + k × (t − 1))

Base(R) = B0 × M^(R − 1)          // bước nhảy giữa các đại cảnh giới
```

Hệ số illustrative: `B0 = 100`, `M = 3.2` (mỗi đại cảnh giới đắt ~3.2×), `k = 0.35` (tầng 9 đắt gấp 3.8×
tầng 1 trong cùng cảnh giới).

**Bảng ví dụ (exp cần cho 1 lần đột phá tầng):**

| Mốc | R | t | Base(R) | Hệ số tầng | EXP_cần |
|---|---|---|---|---|---|
| Đầu game | 1 | 1 | 100 | 1.00 | 100 |
| Cuối cảnh giới 1 | 1 | 9 | 100 | 3.80 | 380 |
| Giữa game | 5 | 1 | 10.486 | 1.00 | 10.486 |
| Giữa game | 5 | 9 | 10.486 | 3.80 | 39.847 |
| Cuối game | 10 | 1 | 3.518.437 | 1.00 | 3.518.437 |
| Cuối game | 10 | 9 | 3.518.437 | 3.80 | 13.370.062 |

**Tổng exp để đi hết 1 cảnh giới R** (9 tầng) ≈ `Base(R) × Σ(1 + k(t−1)) = Base(R) × 9 × (1 + k×4) = Base(R) × 21.6`.

**Mở rộng cho tầng sâu (t = 10…36):** dùng CÙNG công thức `EXP_cần(R, t) = Base(R) × (1 + k(t−1))`, kéo dài
t vượt 9. Ví dụ `t=36 ⇒ hệ số tầng = 1 + 0.35×35 = 13.25×` Base(R). Vì hệ số tầng tăng tuyến tính, **mỗi
tầng sâu càng về sau càng đắt**, biến việc leo tới cực cảnh thành khoản đầu tư thời gian lớn — chính là "giá"
của cơ chế trì hoãn đột phá (xem mục Tầng sâu / Cực cảnh). Tổng exp tích từ tầng 9→36 ≈ `Base(R) × 27 ×
(1 + k×(8+35)/2) ≈ Base(R) × 230` — gấp ~10× chi phí đi hết 9 tầng chuẩn.

### 2. Tốc độ tu luyện (cultivation rate)

```
Rate_online(R) = Rate0 × S^(R − 1)      // exp/giờ khi online, scale theo cảnh giới
Rate_offline(R) = Rate_online(R) × f_off
EXP_offline_thực = min(thời_gian_offline, Cap_h) × Rate_offline(R)
```

Hệ số illustrative: `Rate0 = 200 exp/h`, `S = 2.6` (tốc độ tu luyện tăng ~2.6× mỗi đại cảnh giới nhờ công
pháp/trang bị mở khoá), `f_off = 0.5` (offline = 50% online), `Cap_h = 12h` (tích luỹ offline tối đa 12
giờ, thu hoạch khi mở lại).

**Lý do M > S (3.2 > 2.6):** chi phí (M) tăng NHANH HƠN tốc độ (S) một chút ⇒ thời gian lên mỗi tầng
**dài dần có kiểm soát** (tỉ lệ 3.2/2.6 ≈ 1.23× mỗi cảnh giới). Đây là cách tạo cảm giác "càng lên cao càng
gian nan" (chống nhàm chán) mà KHÔNG dựng wall dốc đứng. Nếu simulation cho thấy quá dốc → giảm M hoặc tăng
S; nếu quá phẳng (nhàm) → tăng M.

**Bảng ví dụ (thời gian ONLINE để qua 1 tầng = EXP_cần / Rate_online):**

| R | t | EXP_cần | Rate_online (exp/h) | Thời gian online |
|---|---|---|---|---|
| 1 | 1 | 100 | 200 | 0,5 h |
| 1 | 9 | 380 | 200 | 1,9 h |
| 5 | 1 | 10.486 | 9.139 | 1,15 h |
| 5 | 9 | 39.847 | 9.139 | 4,36 h |
| 10 | 1 | 3.518.437 | 1.085.900 | 3,24 h |
| 10 | 9 | 13.370.062 | 1.085.900 | 12,3 h |

> Diễn giải: thời gian/tầng tăng từ ~0,5h (đầu) lên ~12h (cuối) — lũy tiến mượt ~6,5× qua toàn ladder, KHÔNG
> có nhảy vọt đột ngột. Với người chơi casual chủ yếu idle (online ít, offline + cap bù vào), thời gian
> thực để hoàn thành ladder sẽ dài hơn bảng online thuần này — xem mục Pacing.

### 3. Chi phí đột phá tăng theo cấp (SỐ LƯỢNG tài nguyên, KHÔNG định loại/giá)

> **Ranh giới:** tôi định nghĩa "cần BAO NHIÊU đơn vị tài nguyên đột phá" theo đường cong; **LOẠI tài nguyên
> gì và GIÁ trị kinh tế** thuộc `game-economy-designer` (Open Question ECON-1).

```
Cost_độtphá(R) = C0 × D^(R − 1)      // số đơn vị tài nguyên cần cho đột phá ĐẠI cảnh giới R→R+1
```

Illustrative: `C0 = 10 đơn vị`, `D = 2.2`. Chi phí này chỉ áp cho đột phá **đại** cảnh giới (tầng nhỏ miễn
phí tài nguyên, chỉ tốn exp).

| Đột phá | R | Cost (đơn vị tài nguyên đột phá) | Ghi chú |
|---|---|---|---|
| CG1 → CG2 | 1 | 10 | thường |
| CG3 → CG4 | 3 | 48 | thường |
| CG4 → CG5 | 4 | 106 | **cổng phi thăng** Tu Chân→Linh (đề xuất ×1.5 phụ phí) |
| CG5 → CG6 | 5 | 234 | thường |
| CG8 → CG9 | 8 | 2.494 | **cổng phi thăng** Linh→Tiên (hết core arc) |
| R12 → R13 | 12 | ~58.000 | **cổng phi thăng** Tiên→Thần |
| R16 → R17 | 16 | ~1.36 triệu | **cổng phi thăng** Thần→**Hỗn Độn** |
| R20 → R21 | 20 | ~31.8 triệu | **cổng phi thăng** Hỗn Độn→**Hồng Mông** |
| R24 → R25 | 24 | ~745 triệu | **cổng phi thăng** Hồng Mông→**Bản Nguyên** (frontier) |

> Đường cong `D=2.2` kéo tới R24+ cho số cực lớn (idle-friendly, endgame). **Cổng phi thăng** đề xuất cộng
> phụ phí (×1.5) để nghi thức "nặng" hơn đột phá thường. Số minh hoạ — economy chốt loại tài nguyên & tốc độ
> tích luỹ (ECON-1), đặc biệt bảo đảm không tạo wall tài nguyên ở các cổng phi thăng Giới cao (5→6→7).

**Nguyên tắc cân bằng:** tốc độ tích luỹ tài nguyên đột phá (do economy định nghĩa) PHẢI đồng pha với
`Cost_độtphá(R)` sao cho tài nguyên **không trở thành wall song song** với exp. Đề xuất: thời gian tích đủ
tài nguyên cho 1 đột phá đại cảnh giới ≈ 50–100% thời gian tu đủ exp của cảnh giới đó (để tạo cảm giác "chuẩn
bị đột phá" nhưng không chặn đứng). Con số chính xác chờ economy + simulation.

### 4. Điều chỉnh cho Đa Giới (Giới-boost chống wall endgame)

> Cần thiết vì ladder đã dài gấp ~1.6–2× (10 → 16+). Nếu không, các Giới cao sẽ biến thành wall dốc đứng.

Khi **phi thăng sang Giới mới**, áp 1 cú nhảy bội số một lần vào tốc độ tu luyện nền:

```
Rate_online(R) = Rate0 × S^(R−1) × G^(g−1)
```

Với `g` = chỉ số Giới (1…7+; Phàm Giới g=0 không áp boost vì pre-cultivation), `G` = Giới-boost (đề xuất **G = 2.0**: mỗi lần phi thăng tu nhanh gấp đôi
ngoài phần `S` thông thường). Tác dụng: ngay sau mỗi cổng phi thăng, thời gian/tầng **giảm mạnh** → tạo cảm
giác "sang thế giới mới, tu vi tăng vọt", đúng vai trò "renewal" mà prestige từng giữ, **mà không reset tiến
độ**.

**Minh hoạ tác động** (thời gian/tầng tương đối, chuẩn hoá tầng đầu Giới 1 = 1.0, chỉ để thấy HÌNH DẠNG):

| Giới | Cảnh giới đầu Giới (R) | Hệ số thời gian/tầng KHÔNG Giới-boost | CÓ Giới-boost (G=2) |
|---|---|---|---|
| 1 Tu Chân | 1 | 1.0 | 1.0 |
| 2 Linh | 5 | ~2.3 | ~1.15 |
| 3 Tiên | 9 | ~5.2 | ~1.3 |
| 4 Thần | 13 | ~11.9 | ~1.5 |

> Diễn giải: không Giới-boost, Giới 4 chậm ~12× Giới 1 (wall). Với G=2, mỗi đầu Giới "reset mềm" về ~1.0–1.5×
> → leo đều, mỗi Giới là một "arc" có nhịp riêng thay vì dốc tích luỹ vô hạn. **Con số G, S, M phải đồng
> chỉnh lại bằng SIM-1 bản mở rộng** (xem Open Questions). Các Giới cao (Hỗn Độn R17–20, Hồng Mông R21–24,
> Bản Nguyên R25+) tiếp tục quy tắc này — với ladder dài hơn, cần kiểm Giới-boost có giữ thời gian/tầng ở
> Giới 6–7 trong ngưỡng chịu đựng endgame (SIM-2).

---

## Progression Pacing

> **Giả định pacing tổng (giữ nguyên — founder xác nhận casual):** đối tượng casual chơi **15–30 phút chủ
> động/ngày** + idle offline.
> **Định nghĩa lại "ladder chính ~2–3 tháng" cho cấu trúc đa Giới:** "core arc" = **Tu Chân Giới + Linh
> Giới (CG1→CG8)** ≈ **2–3 tháng** (tương đương sức nặng ladder 10 cảnh giới cũ). Từ **Tiên Giới trở lên
> (CG9+)** là **long-tail endgame thay prestige** — nhịp chậm hơn, kéo dài nhiều tháng, nuôi bằng Giới mới
> + content update (đặc biệt Hỗn Độn Giới). Giữ pacing casual, KHÔNG ép cày.

### Phân giai đoạn

| Giai đoạn | Cảnh giới / Giới | Thời gian mục tiêu (giả định) | Mục tiêu trải nghiệm |
|---|---|---|---|
| **Early (Onboarding)** | Phàm Giới (R0) → R1–R2 (Tu Chân) | ~2–4 ngày | **Phàm Giới dạy loop & "khai mở linh căn"** vào tu luyện; đột phá liên tục & dễ, "nghiện" nhịp nhanh |
| **Mid (Core loop)** | CG3–CG6 (Tu Chân cuối → Linh giữa) | ~3–6 tuần | Loop ổn định; phi thăng Linh Giới; **mở path Ma Pháp/Dị Nhân**; thí luyện sâu |
| **Late (Thử thách)** | CG7–CG8 (Linh cuối) | ~2–4 tuần | Nhịp chậm lại, rủi ro đột phá cao; lần đầu cân nhắc **tầng sâu**; hết "core arc" |
| **Endgame (Đa Giới)** | Tiên/Thần/Hỗn Độn/Hồng Mông + Bản Nguyên | Nhiều tháng → mở rộng | Phi thăng Giới cao, tầng sâu/cực cảnh, leo **Bản Nguyên Giới** (frontier luôn mở) |

> **Thay cho dòng "Endgame (Prestige)" cũ:** không còn reset. Động lực dài hạn đến từ **phi thăng Giới mới
> + Hỗn Độn Giới luôn mở** (world-gating) — đã CHỐT là cơ chế retention chính (ASSUMP-3). Season/leaderboard
> đã hạ xuống "ý tưởng tương lai tuỳ chọn", không nằm trong bản đầu.

### Roadmap build (thứ tự triển khai — founder quyết, cho combat/economy biết ưu tiên)

> **Vì chốt Model B (4 ladder riêng), không build cả 4 path cùng lúc.** Founder dự kiến build tuần tự:

| Thứ tự | Path | Mục tiêu giai đoạn | Ý nghĩa cho các agent khác |
|---|---|---|---|
| **1 (trước nhất)** | **Luyện Khí** (tu tiên cổ điển) | Dựng & test **toàn bộ core loop** (idle → đột phá → thí luyện → Cơ Duyên → phi thăng) trên 1 path hoàn chỉnh | **Combat/Economy ưu tiên thiết kế cho Luyện Khí trước**: power-tier, tài nguyên đột phá, Cơ Duyên — chỉ cho path này ở vòng đầu |
| 2 | Luyện Thể | Thêm path nền tảng thứ 2 (ladder "ít cảnh giới, dày tầng") | Mở rộng sau khi core loop đã validate |
| 3 | Ma Pháp | Path fantasy (cơ chế "cấp pháp thuật" riêng) | Cần combat + lore đồng thiết kế trục phụ nguyên tố |
| 4 | Dị Nhân | Path huyết mạch/đột biến (cơ chế đặc biệt) | Cần combat thiết kế cơ chế đặc thù từng mốc |

> **Hệ quả cho các agent:** đừng dàn công sức cho cả 4 path ngay. Khoá chặt & polish **Luyện Khí end-to-end**
> trước (progression + combat + economy + lore của riêng Luyện Khí), chứng minh core loop vui, rồi mới nhân
> bản sang 3 path còn lại. Điều này cũng giúp **giảm rủi ro ~4× chi phí của Model B** bằng cách học từ path
> đầu trước khi cam kết 3 path sau.

### Chống "wall" (kẹt tiến độ)

1. **M > S nhẹ (1.23×/cảnh giới), không dốc đứng** — đã thiết kế ở trên để thời gian/tầng tăng mượt.
2. **Catch-up cho người quay lại:** offline cap 12h đảm bảo người chơi lỡ 1–2 ngày không tụt hẳn; đề xuất
   thêm **"linh khí tích tụ"**: khi offline vượt cap, phần vượt được quy đổi 1 phần nhỏ (vd 10%) thành exp
   bù khi mở lại — tránh cảm giác "mất trắng" (số % chính xác chờ simulation).
3. **Điểm giảm tốc chi phí (soft catch-up) theo mốc:** mỗi khi lên 1 đại cảnh giới mới, mở khoá 1 nấc tăng
   `Rate_online` (đã nằm trong `S`) ⇒ tự động "nới" wall ngay sau mỗi cột mốc lớn, tạo cảm giác "đột phá
   xong tu nhanh hơn hẳn".
4. **Theo dõi tín hiệu wall qua simulation:** nếu thời gian lên 1 tầng vượt ngưỡng chịu đựng (đề xuất
   **không tầng nào > 24h idle thực** ở mid-game, **> 48h** ở late-game), là cờ đỏ cần tinh chỉnh M/S.

### Chống "quá dễ / nhàm chán"

1. **Kéo giãn bằng nội dung, KHÔNG bằng tường tiền** (tiền là domain economy): neo mỗi đại cảnh giới với
   ít nhất 1 thứ mới (loại thí luyện mới / cơ chế tu luyện mới / mở khu vực), để mỗi cột mốc có "lý do tường
   thuật" để chờ đợi.
2. **Nghi thức đột phá đại cảnh giới có rủi ro** tạo cao trào, phá sự đều đều của đột phá tầng nhỏ.
3. **Milestone rewards gắn cảnh giới** (định nghĩa LOẠI phần thưởng progression, KHÔNG định giá trị
   currency): mở công pháp mới, slot mới, buff tu luyện vĩnh viễn tại các mốc CG chẵn.
4. **First-time-clear bonus cho thí luyện:** thưởng progression một lần cho lần đầu clear mỗi ải → tạo động
   lực chủ động thử thách bên cạnh idle. (Giá trị thưởng economy xác nhận — ECON-3.)

### Giả thuyết playtest/simulation cần chạy trước khi lock số

- **SIM-1 (cập nhật cho 16+ cảnh giới):** Mô phỏng "thời gian idle thực" với bộ (M, S, **G Giới-boost**,
  f_off, Cap_h). Xác nhận **CG1→CG8 (core arc) ≈ 2–3 tháng** và các Giới cao (9–16) lên đều, KHÔNG wall.
- **SIM-2:** Quét thời gian/tầng toàn bộ 144 mốc (16×9), đánh dấu tầng nào vượt ngưỡng wall (24h mid / 48h
  late / mềm hơn ở endgame); kiểm tra hiệu quả Giới-boost "reset mềm" tại mỗi đầu Giới.
- **SIM-3:** Phân phối số lần tẩu hoả nhập ma trung bình với `P_success(R)` — "đau nhưng không ức chế"
  (đề xuất trung bình ≤ 3–4 lần thất bại trên core arc cho người không dùng hộ đạo).
- **SIM-4 (tầng sâu/cực cảnh):** Mô phỏng giá trị kỳ vọng của việc trì hoãn tới tầng d (9→36): so EV(bonus)
  vs EV(mất do fail) + chi phí thời gian. Xác nhận **sweet spot ~15–24** và cực cảnh (36) là nước đi liều/
  hiếm, KHÔNG phải tối ưu mặc định. Tinh chỉnh `Bonus_max`, `ΔRisk`, hàm mũ (0.8 / 1.5) theo kết quả.
- **SIM-5 (path balance — nay NẶNG hơn vì Model B):** với Model B, 4 path có **exp curve + số cảnh giới
  RIÊNG** nên **KHÔNG tự động bằng nhau về thời gian** — balance giờ là bài toán thật, không phải chỉ kiểm
  lỗi cấu hình. Cần sim thời gian "đi hết core arc" của TỪNG path, đảm bảo không path nào nhanh/chậm lệch
  quá (đề xuất ngưỡng ±15–20% so với Luyện Khí baseline) để tránh "path tối ưu" áp đảo meta. **Chạy khi mỗi
  path được build** (theo Roadmap), không cần chờ đủ 4 path. Phần "path có cân bằng SỨC MẠNH combat không"
  thuộc `combat-designer`.
- **SIM-6 (variance Cơ Duyên — mới):** mô phỏng phân phối `ActualBonus = Min(e) + CoDuyen_roll×(Max−Min)`
  để kiểm tra variance do Cơ Duyên có cho cảm giác "tích sâu bõ công" (sàn đủ cao) mà vẫn "kỳ ngộ hên-xui"
  (trần cần may). Tinh chỉnh `floor_ratio`, phân phối của `CoDuyen_roll` (phụ thuộc định nghĩa tài nguyên
  Cơ Duyên — ECON-6) trước khi lock.

---

## Open Questions (Combat / Economy / Lore / Founder)

### Cho Combat Designer
- **CB-1:** Mỗi đại cảnh giới map sang "power tier" combat như thế nào về chỉ số? Tôi chỉ định nghĩa quan hệ
  hệ thống "1 đại cảnh giới = 1 power tier"; scaling chỉ số/sát thương là của bạn.
- **CB-2:** Tiểu cảnh giới (9 tầng) có cần cung cấp bước tăng chỉ số mượt giữa 2 power tier không, hay combat
  chỉ đọc đại cảnh giới? Ảnh hưởng tới việc tầng nhỏ "có cảm giác mạnh lên" hay chỉ là mốc exp.
- **CB-3:** Thí luyện/Combat có gate theo đúng chỉ số đại cảnh giới của người chơi không (để first-time-clear
  khả thi đúng lúc)? Cần thống nhất điều kiện mở ải khớp mốc cảnh giới.
- **CB-4:** Thắng thí luyện có yêu cầu buff/điều kiện combat đặc biệt nào ngoài "đủ cảnh giới" không? Nếu có,
  cần phản ánh vào điều kiện cổng của progression.
- **CB-5 (đa path — stat, nay theo Model B):** founder đã chốt **Model B** (mỗi path ladder + power-tier
  RIÊNG). Mỗi path quy 1 power-tier thành hồ sơ stat gì (Luyện Thể→HP/DEF, Luyện Khí→linh lực/skill, Ma
  Pháp→nguyên tố/debuff)? Vì các path có số cảnh giới khác nhau, **power-tier từng path cần thiết kế riêng**
  (không map 1-1 giữa path). **Ưu tiên Luyện Khí trước** (Roadmap). Tôi định nghĩa cấu trúc cảnh giới; giá
  trị stat là của bạn.
- **CB-6 (Dị Nhân — cơ chế đặc biệt):** path Dị Nhân cần một **cơ chế combat riêng** (không theo khuôn
  3 path kia); ladder "ít mốc, mỗi mốc đột biến lớn". Cần bạn thiết kế cơ chế đó; tôi chỉ cấp "slot mốc
  cảnh giới để mở năng lực Dị Nhân". (Build sau cùng theo Roadmap.)
- **CB-7 (bonus tầng sâu — nay là RANGE do Cơ Duyên):** bonus đột phá từ tầng sâu không còn là 1 con số
  tất định mà là `ActualBonus ∈ [Min(e), Max(e)]` (`Max` tối đa +120% ở cực cảnh), điểm rơi do Cơ Duyên.
  Bonus (dù rơi ở đâu) quy thành stat combat cụ thể ra sao là của bạn — thiết kế sao cho biên độ ngẫu nhiên
  này **cảm nhận được** trong combat (vd ảnh hưởng 1 chỉ số chính rõ ràng). Tôi định nghĩa range %; ánh xạ
  sang chỉ số là của bạn.
- **CB-8 (multi-path — tổ hợp sức mạnh, MỚI — founder chốt PATH-3):** nhân vật nuôi NHIỀU path đồng thời →
  sức mạnh combat là **tổ hợp của tất cả path đang mở** (mỗi path ở cảnh giới riêng), không còn là 1 giá
  trị đơn. Cần bạn thiết kế **cách cộng gộp/tương tác stat giữa các path** (cộng thẳng / trọng số / synergy
  / diminishing khi dàn đều?) khi các path được build. Tôi chỉ cấp "mỗi path có tiến độ cảnh giới độc lập
  làm input". Liên quan trực tiếp đề xuất giới hạn tốc độ multi-path (xem mục Hệ quả multi-path) — cần bạn
  + founder xác nhận khẩu vị.

### Cho Economy Designer
- **ECON-1:** LOẠI tài nguyên đột phá là gì, và tốc độ tích luỹ/giá trị? Tôi đã định nghĩa đường cong SỐ
  LƯỢNG `Cost_độtphá(R) = C0 × D^(R−1)` (nay mở rộng tới CG16+); cần bạn gán tài nguyên thật & đảm bảo tốc
  độ tích luỹ đồng pha (không tạo wall song song), kể cả ở cổng phi thăng (chi phí nặng hơn).
- **ECON-2:** Có vật phẩm tăng tỉ lệ đột phá / chống phạt tẩu hoả (gồm cả nhánh "nghịch thiên tích luỹ" khi
  cực cảnh) không? Tôi để sẵn slot cơ chế; bạn quyết định có tồn tại + định giá.
- **ECON-3:** Giá trị phần thưởng thí luyện & first-time-clear bonus (currency/vật phẩm)? Tôi chỉ định
  nghĩa LOẠI thưởng progression; giá trị kinh tế là của bạn.
- **ECON-4 (phi thăng Giới — retention đã chốt world-gating):** Phi thăng Giới có thưởng currency/vật phẩm
  mốc lớn không (không reset)? Tôi định nghĩa khung "có thưởng mốc phi thăng"; giá trị kinh tế là của bạn.
  *Lưu ý:* "nội dung mùa/raid Giới" đã **hạ xuống ý tưởng tương lai tuỳ chọn** (ASSUMP-3) — chưa cần định
  giá ở bản đầu.
- **ECON-5 (meta ngang — HOÃN):** phương án "đạo tâm/di sản" đã hạ xuống ý tưởng tương lai (ASSUMP-3), chưa
  cần thiết kế economy ở bản đầu. Giữ lại để tham chiếu khi/nếu founder bật sau.
- **ECON-6 (Cơ Duyên — MỚI, quan trọng cho cơ chế tầng sâu):** cơ chế "Cơ Duyên" quyết định điểm rơi bonus
  trong range tầng sâu (`ActualBonus = Min + CoDuyen_roll × (Max−Min)`). Cần bạn định nghĩa **"Cơ Duyên" là
  gì về mặt tài nguyên/kinh tế**: (a) random thuần [0,1] mỗi lần đột phá (không tốn gì, công bằng, ít chiều
  sâu kinh tế), hay (b) một **tài nguyên/stat tích luỹ** (farm qua thí luyện/kỳ ngộ, hoặc mua?) kéo kỳ vọng
  `CoDuyen_roll` lên cao → tạo trục tiêu tài nguyên mới. Nếu (b): cần đảm bảo không biến bonus thành
  pay-to-win cứng (founder nói "không cần cân bằng chặt" nhưng vẫn cần tránh phá hỏng cảm giác kỳ ngộ). Tôi
  chỉ định nghĩa **vị trí & vai trò của roll trong công thức**; nguồn/giá/farm-rate của Cơ Duyên là của bạn.
  > **✅ DUYỆT TINH THẦN (2026-12-03):** economy đã hiện thực hoá ECON-6 bằng `CoDuyen_roll = U^(1/(1+c))`,
  > `c∈[0,3]`, kỳ vọng kéo từ 0.50→0.80 range (`docs/economy/resources.md` mục 4). Progression xác nhận hàm
  > này **nhất quán với ý định gốc** của cơ chế Cơ Duyên: (1) variance KHÔNG biến mất kể cả khi farm max —
  > ở `c=3`, SD của roll ≈0.16 trên [0,1], người farm vẫn có thể "nghịch duyên" trúng thấp, người đen vẫn
  > có thể trúng cao → giữ đúng "cảm giác kỳ ngộ ngẫu nhiên" founder yêu cầu, KHÔNG biến thành tất định;
  > (2) kỳ vọng chặn ở 0.80 (không chạm 1.0) khớp nguyên tắc "tích sâu + may mắn vẫn vượt được Khí Vận cao".
  > Chốt tinh thần; con số `c_max`/nguồn farm thuộc economy, chờ SIM-6 kiểm phân phối trước khi lock.
- **ECON-7 (multi-path — nhân rộng tài nguyên, MỚI — founder chốt PATH-3):** nhân vật nuôi nhiều path đồng
  thời → mỗi path đang mở cần **dòng tài nguyên đột phá độc lập** (không chỉ Luyện Khí). Cần bạn nhân rộng
  mô hình tài nguyên (ECON-1) cho từng path + cân tốc độ tích luỹ khi người chơi chia nguồn lực cho nhiều
  path song song. Liên quan đề xuất giới hạn tốc độ idle multi-path (nếu chọn phương án "bể tu luyện chung
  phân bổ %", đó là cơ chế kinh tế cần bạn đồng thiết kế).

### Cho Lore / Narrative Writer
- **LORE-1 (nay PER-PATH, data-driven):** founder chốt **Model B** → mỗi path có **bộ tên cảnh giới RIÊNG**.
  Cần đặt tên chính thức cho đại cảnh giới + tầng của **từng path** (Hán-Việt cho Luyện Khí/Luyện Thể; thuật
  ngữ phương Tây cho Ma Pháp; tên riêng cho Dị Nhân). Số lượng đại cảnh giới mỗi path/mỗi Giới là **data-driven,
  founder tự chỉnh** — hãy đặt tên theo khung "N mốc/Giới" linh hoạt, không cố định 16. **Ưu tiên bộ tên
  Luyện Khí trước** (path build đầu — Roadmap). Kèm: tên 9 tầng (Sơ/Trung/Hậu Kỳ/Đỉnh Phong hay cửu tầng
  đánh số?) + tên nghi thức đột phá & tên cơ chế rủi ro ("tẩu hoả nhập ma" tạm).
- **LORE-2 (nay 8 Giới):** Tên chính thức & ý nghĩa **8 Giới** (tạm: **Phàm** / Tu Chân / Linh / Tiên /
  Thần / Hỗn Độn / **Hồng Mông** / **Bản Nguyên**) + tên **cổng phi thăng** (tạm dùng "độ kiếp") + tên
  "khai mở linh căn" (Phàm→Tu Chân) + khung tường thuật mỗi Giới. (8 Giới dùng chung cho cả 4 path — chỉ
  đặt tên 1 lần.) *Gợi ý tinh thần Đạo giáo đã có: Phàm = thế giới người thường; Hồng Mông = hỗn mang
  nguyên thuỷ sâu hơn Hỗn Độn; Bản Nguyên = cõi nguồn cội tối hậu — lore khai triển chi tiết.*
- **LORE-3:** Tên chính thức **4 lộ trình tu luyện** (tạm: Luyện Khí / Luyện Thể / Ma Pháp / Dị Nhân) +
  tên **nhánh rủi ro cao của tầng sâu** (tạm "Nghịch Thiên Tích Luỹ").
- **LORE-4 (MỚI — "Cơ Duyên"):** đặt tên & mô tả flavor cho khái niệm **"Cơ Duyên"** (vận số/kỳ ngộ quyết
  định điểm rơi bonus khi đột phá tầng sâu). Đây là khái niệm **quen thuộc trong tu tiên** (cơ duyên, kỳ
  ngộ, thiên phú, khí vận) — không cần bịa mới, nhưng cần mô tả nó biểu hiện thế nào trong game này (vì sao
  cùng tích sâu mà người nhận bonus cao, người thấp), ăn khớp với định nghĩa tài nguyên của economy (ECON-6).

### Giả định cần Founder xác nhận (trước khi lock thiết kế)
- **ASSUMP-1 (pacing target):** Casual 15–30 phút chủ động/ngày; **core arc (Tu Chân + Linh Giới, CG1→CG8)
  ≈ 2–3 tháng**, Giới cao là long-tail. → Đồng ý định nghĩa lại này? (Pacing casual giữ nguyên theo founder.)
- **ASSUMP-2 (số cảnh giới — ✅ ĐÃ CHỐT 2026-11-28):** founder KHÔNG hard-code con số, muốn **data-driven**
  tự chỉnh sau. Đã tham số hóa (`N[path][g]`, `T_chuẩn`, `T_max`); bảng số hiện tại là **placeholder**
  (gợi ý 4 đại cảnh giới/Giới cho Luyện Khí). Không còn câu hỏi mở — founder chỉnh số qua config khi cần.
- **ASSUMP-3 (retention — ✅ ĐÃ CHỐT 2026-11-28):** cơ chế retention CHÍNH = **world-gating** ("tu tới cảnh
  giới nào thì mở map Giới tương ứng") + Hỗn Độn Giới luôn mở. Season/leaderboard/đạo tâm đã **hạ xuống ý
  tưởng tương lai tuỳ chọn**, KHÔNG cần bản đầu. Rủi ro còn lại: cadence content pipeline (live-ops, không
  chặn bản đầu).
- **ASSUMP-4 (rủi ro + tầng sâu — ✅ ĐÃ CHỐT 2026-11-28):** founder từ chối bonus/risk CỐ ĐỊNH, thay bằng
  **mô hình Cơ Duyên**: tầng sâu quyết định RANGE `[Min(e), Max(e)]`, Cơ Duyên quyết định điểm rơi. Risk
  (tẩu hoả) giữ nguyên. "Không cần cân bằng chặt" — chấp nhận variance ngẫu nhiên. Còn phụ thuộc ECON-6
  (định nghĩa tài nguyên Cơ Duyên) + LORE-4 (tên/flavor) + SIM-6 (variance) trước khi lock số.
- **ASSUMP-5 (offline model):** Offline = 50% online, cap 12h. → Cap dài hơn (24h) hay ngắn hơn (6h)?
- **ASSUMP-6 (nền tảng):** Mobile-first. Nếu ưu tiên PC/web sớm, nhịp cần điều chỉnh.
- **PATH-1 (mô hình đa path — ✅ ĐÃ CHỐT 2026-11-28):** founder chọn **Model B** (mỗi path ladder + tên +
  exp curve riêng), bác Model A. Đã chấp nhận chi phí ~4×. Build tuần tự **Luyện Khí trước** (Roadmap).
- **PATH-2 (path theo Giới):** Xác nhận Ma Pháp + Dị Nhân mở từ **Linh Giới (Giới 2)**; có muốn dành thêm
  path/cơ chế đặc thù cho Tiên/Thần Giới làm công cụ kéo giãn pacing endgame không?
- **PATH-3 (multi-path — ✅ ĐÃ CHỐT 2026-11-28):** founder chọn **nuôi song song nhiều path trên cùng 1
  nhân vật** (KHÔNG class-exclusive). 1 nhân vật có thể đồng thời tu Luyện Khí + Luyện Thể + Ma Pháp + Dị
  Nhân, mỗi path tiến độ độc lập theo ladder riêng. Không mâu thuẫn Roadmap (thứ tự implementation). Hệ quả
  đã chuyển thành CB-8 (combat tổ hợp stat), ECON-7 (nhân rộng tài nguyên/path) + đề xuất mở về giới hạn
  tốc độ multi-path (cần founder/combat xác nhận).

---

## Changelog
- 2026-11-28: Khởi tạo GDD đầu tiên của project (lý do: chưa có file GDD nào tồn tại; tạo bản thiết kế gốc
  cho Core Loop + Hệ thống Cảnh giới + Công thức tăng trưởng + Pacing, với toàn bộ số liệu đánh dấu
  "illustrative, cần simulation" và đầy đủ Open Questions/Assumptions do đây là lần thiết kế đầu, nhiều
  giả định chưa được founder/các agent khác xác nhận).
- 2026-11-28: Mở rộng lớn theo quyết định founder (lý do: founder trả lời 4 câu hỏi theo hướng MỞ RỘNG
  thiết kế). (1) **Đa lộ trình tu luyện:** thêm 4 path (Luyện Khí/Luyện Thể/Ma Pháp/Dị Nhân), đề xuất mô
  hình A (ladder chung + hồ sơ path) làm mặc định, nêu rõ phương án B. (2) **Đa Giới thay prestige:** thêm
  hệ thống 5 Giới (Tu Chân/Linh/Tiên/Thần/Hỗn Độn), **mở rộng 10→16 đại cảnh giới cố định (4/Giới) + Hỗn
  Độn mở rộng**, repurpose "Độ Kiếp" thành cổng phi thăng, thêm Giới-boost chống wall; ghi rõ **rủi ro
  retention khi bỏ prestige** + 3 phương án thay thế. (3) **Cơ chế tầng sâu/cực cảnh:** trì hoãn đột phá
  tới tối đa tầng 36, bonus diminishing + rủi ro accelerating (nhánh "Nghịch Thiên Tích Luỹ" placeholder),
  bảng ví dụ 4 mốc. Cập nhật Pacing, SIM-1..5, Open Questions (CB-5..7, ECON-4 mới/ECON-5, LORE-1..3,
  ASSUMP-1..3 cập nhật, PATH-1..2). Tất cả số vẫn illustrative, cần simulation trước khi lock.
- 2026-11-28: Chốt 4 câu hỏi mở theo quyết định founder (lý do: chốt Model B đa ladder, tham số hóa số cảnh
  giới, xác nhận retention bằng world-gating, đổi cơ chế tầng sâu sang mô hình Cơ Duyên ngẫu nhiên).
  (1) **PATH-1 → Model B:** mỗi path có ladder/tên/exp curve RIÊNG; giữ chung khung 5 Giới/world-gating;
  ghi rõ đánh đổi ~4× công việc (founder đã xác nhận); thêm **Roadmap build tuần tự** (Luyện Khí trước).
  Viết lại mục Đa Lộ Trình (bỏ "Model A mặc định", thêm khung cấu trúc riêng 4 path + placeholder tên).
  (2) **ASSUMP-2 → data-driven:** tham số hóa số đại cảnh giới (`N[path][g]`, `T_chuẩn`, `T_max`); công
  thức viết theo biến `R` tổng quát; bảng số thành PLACEHOLDER. (3) **ASSUMP-3 → retention world-gating:**
  xác nhận là cơ chế chính; hạ season/leaderboard/đạo tâm xuống "ý tưởng tương lai tuỳ chọn". (4) **ASSUMP-4
  → Cơ Duyên:** thay Bonus(e) tất định bằng `ActualBonus = Min(e) + CoDuyen_roll × (Max(e)−Min(e))`, tầng
  sâu quyết định RANGE, Cơ Duyên quyết định điểm rơi; risk giữ nguyên. Cập nhật Open Questions: CB-5..7
  (theo Model B + range bonus), ECON-4/5 (retention hạ cấp), **ECON-6 mới** (định nghĩa tài nguyên Cơ
  Duyên), LORE-1 (per-path, data-driven), **LORE-4 mới** (tên/flavor Cơ Duyên), **SIM-5 viết lại + SIM-6
  mới** (variance Cơ Duyên), đánh dấu ASSUMP-2/3/4 & PATH-1 ĐÃ CHỐT, thêm PATH-3. Số vẫn illustrative.
- 2026-11-28: Chốt PATH-3 — **multi-path đồng thời trên 1 nhân vật** (lý do: founder xác nhận không chọn 1
  path class-exclusive mà nuôi song song Luyện Khí + Luyện Thể + Ma Pháp + Dị Nhân, mỗi path tiến độ độc
  lập). Ghi rõ không mâu thuẫn Roadmap build tuần tự (implementation order vs design vision). Thêm mục "Hệ
  quả của multi-path đồng thời": sức mạnh combat là TỔ HỢP nhiều path (→ CB-8 mới), economy nhân rộng tài
  nguyên/path (→ ECON-7 mới), và **đề xuất mở** về giới hạn tốc độ idle multi-path (path chính full rate /
  path phụ giảm, hoặc unlock slot, hoặc bể tu luyện chung) — đánh dấu RÕ cần founder/combat xác nhận, chưa
  tự quyết; cần re-sim pacing với giả định multi-path. Đóng PATH-3. **Toàn bộ open question thuộc phạm vi
  progression-designer (PATH-1/3, ASSUMP-2/3/4) đã giải quyết**; phần còn mở đều thuộc combat/economy/lore
  hoặc chờ founder xác nhận khẩu vị giới hạn multi-path.
- 2026-11-28: Thêm 3 Giới → cấu trúc **8 Giới** (lý do: founder mở rộng world-gating theo tinh thần Đạo
  giáo). (1) **Phàm Giới** chèn TRƯỚC Tu Chân, là **R0 pre-cultivation** (map tutorial/onboarding, không
  tính vào ladder path; kết thúc bằng "khai mở linh căn" → R1) — kèm lý do giữ R bắt đầu sạch từ R1.
  (2) **Hỗn Độn Giới** từ "mở vô hạn" được **CHỐT khoảng R17–R20** (placeholder). (3) thêm **Hồng Mông Giới**
  (R21–R24) và **Bản Nguyên Giới** (R25+) — **Bản Nguyên là frontier mở vô hạn MỚI** thay vai trò Hỗn Độn.
  Cập nhật: bảng data-driven cảnh giới, bảng Cấu trúc 8 Giới (World Tiers), cổng phi thăng (nay 6 cổng:
  R4/8/12/16/20/24→kế), bảng Cost (thêm R20→21, R24→25), Giới-boost (g tới 7+), LORE-2 (8 Giới), các mục
  "5 Giới"→"8 Giới", pacing Early (Phàm Giới) & Endgame (Bản Nguyên). Mọi khoảng R vẫn placeholder
  data-driven. Đây là **cấu trúc Giới cuối cùng** theo yêu cầu founder.
- 2026-12-03: Duyệt 2 giao điểm domain từ `game-economy-designer` (`docs/economy/resources.md`). **(1) CHẤP
  NHẬN (a) ĐP-sink khi tẩu hoả:** đổi định nghĩa hậu quả "tẩu hoả nhập ma" trong mục "Điều kiện & nghi thức
  đột phá" thành **2 phần** — (i) −20% exp tầng (giữ nguyên) + (ii) hao một phần tài nguyên đột phá đang
  tích luỹ ("linh nguyên tán loạn"), **% do economy sở hữu** (hiện 30%, GDD chỉ xác nhận cơ chế tồn tại,
  không tự đổi số). Lý do: resource không có failure-sink sẽ "chết" ở R cao (CLAUDE.md #1 — tránh resource
  vô nghĩa); back-of-envelope cho thấy không vi phạm anti-rage-quit (refill ĐP ~0.21× realm-time, exp
  ~0.035×, không rớt cảnh giới, có Hộ Đạo Phù làm van an toàn). Thêm guardrail: (a) ĐP là lớp phạt chủ đạo
  (~6× exp) nên KHÔNG inflate exp-penalty về sau; (b) tổng thuế thất bại ≤ ~15–20% core-arc, chờ SIM-3; (c)
  nhánh Nghịch Thiên (tầng sâu) phạt kép là opt-in hợp lệ, cùng cơ chế ĐP-sink nhất quán. **(2) DUYỆT TINH
  THẦN ECON-6:** xác nhận `CoDuyen_roll = U^(1/(1+c))` (economy mục 4) giữ đúng "kỳ ngộ ngẫu nhiên" — variance
  không mất khi farm max (SD≈0.16 ở c=3), không tất định; con số thuộc economy, chờ SIM-6.
