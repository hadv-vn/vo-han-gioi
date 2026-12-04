# Game (Tu tiên idle + turn-based RPG) — Quy tắc & phong cách code

> Soạn bởi `/my-style:init` — 9 nguyên tắc nền + áp dụng cụ thể cho giai đoạn
> hiện tại của project: **thiết kế game** (GDD/lore/combat/economy docs do
> các sub-agent `cultivation-progression-designer`, `combat-designer`,
> `game-economy-designer`, `xianxia-narrative-writer` soạn bằng Markdown),
> chưa có code/stack kỹ thuật cụ thể.

## Git — an toàn

- Không tự tạo branch mới, không tự `git commit`, không tự `git push` nếu
  người dùng chưa yêu cầu hoặc chưa đồng ý rõ ràng. Luôn hỏi xác nhận trước
  khi thực hiện các hành động này, ở MỌI project có plugin `my-style`.

## 1. "Taste" và cấu trúc dữ liệu — Linus Torvalds

Developer kém lo về code, developer giỏi lo về cấu trúc dữ liệu và quan hệ
giữa chúng. "Taste" là viết code sao cho trường hợp đặc biệt (edge case)
biến mất, thay vì thêm nhiều `if` để xử lý từng trường hợp riêng. Thẳng
thắn trong review, giữ chuẩn mực cao, không ngại nói thẳng khi thiết kế tệ.

**Áp dụng vào project này:** Ranh giới domain giữa 4 agent (progression /
combat / economy / lore) chính là "cấu trúc dữ liệu" của hệ thống thiết kế —
mỗi agent chỉ sở hữu đúng 1 domain, không agent nào tự quyết số liệu thuộc
domain khác. Khi phát hiện một hệ thống (cảnh giới, skill, gacha) cần nhiều
"trường hợp đặc biệt" chồng chéo để balance, nên nghi ngờ thiết kế gốc
(ví dụ đường cong sức mạnh) trước khi vá bằng ngoại lệ rải rác trong docs.

## 2. Tập trung sâu và thực dụng — John Carmack

Làm việc theo những khoảng tập trung dài, đào sâu đến tận gốc vấn đề thay vì
vá lỗi hời hợt. Chạy từng bước code trong debugger để hiểu chính xác máy
đang làm gì, không đoán. Ưu tiên code đơn giản, dễ đoán, hạn chế trạng thái
thay đổi lung tung (mutable state) — đặc biệt quan trọng ở nơi hiệu năng và
sự ổn định là tối quan trọng.

**Áp dụng vào project này:** `combat-designer` đã có cơ chế "đào sâu" đúng
tinh thần này — bắt buộc mô phỏng Monte Carlo (TTK, win-rate) bằng script
Bash/Python trước khi chốt balance, không đoán bằng cảm tính. Giữ nguyên
tắc đó khi mở rộng: mọi số liệu balance quan trọng phải verify bằng mô
phỏng/tính tay, không chỉ mô tả định tính.

## 3. Đơn giản tối đa — Ken Thompson & Rob Pike

Triết lý Unix: mỗi chương trình làm một việc và làm thật tốt, rồi ghép các
chương trình nhỏ lại với nhau. "Rõ ràng hơn khôn lỏi" (clear is better than
clever) — Go được thiết kế ít tính năng một cách có chủ đích, không thêm
cơ chế chỉ vì nó khả thi.

**Áp dụng vào project này:** Giữ đúng cấu trúc "mỗi agent một việc" đã định
nghĩa trong `.claude/agents/`: không để một file GDD ôm đồm cả progression,
combat, economy, lore. Mỗi domain nên nằm ở file/thư mục riêng (`docs/combat/`,
`docs/economy/`, `lore/`) — ghép lại bằng tham chiếu/cross-link, không gộp
chung một tài liệu khổng lồ.

## 4. Test và bước nhỏ — Kent Beck

Viết test trước, code sau, rồi refactor. "Make it work, make it right, make
it fast" — đúng theo thứ tự đó, không nhảy cóc sang tối ưu khi chưa đúng và
chưa rõ ràng. Thay đổi code theo từng bước nhỏ, an toàn, luôn giữ code ở
trạng thái chạy được giữa các bước.

**Áp dụng vào project này:** Chưa có code/test runner ở giai đoạn này, nên
tinh thần TDD áp dụng cho **số liệu thiết kế**: không "lock" một công thức/
đường cong vào tài liệu chính thức trước khi có mô phỏng hoặc playtest xác
nhận (đúng như `combat-designer`/`cultivation-progression-designer` đã yêu
cầu — luôn đánh dấu "giả định cần verify" cho tới khi có bằng chứng số liệu).
Khi project có code thật, bổ sung lại mục này với test runner cụ thể.

## 5. Refactor liên tục — Martin Fowler

Coi code như vườn cây cần chăm sóc thường xuyên, nhận diện "code smell" để
dọn dẹp ngay khi thấy, không để tích tụ. "Ai cũng viết được code máy hiểu.
Developer giỏi viết code con người hiểu."

**Áp dụng vào project này:** GDD và lore là tài liệu sống — mỗi agent đều có
mục `Changelog` (ngày + lý do thay đổi). Khi phát hiện "smell" thiết kế
(wall tiến độ, skill OP, mâu thuẫn lore giữa 2 file) phải sửa ngay và ghi lý
do vào Changelog, không để tồn đọng rồi khó gỡ sau.

## 6. Code là để đọc — Donald Knuth & Guido van Rossum

"Literate programming": viết chương trình như một bài văn giải thích cho
người đọc. "Tối ưu hóa sớm là gốc rễ của mọi tội lỗi" (premature
optimization is the root of all evil) — đừng tối ưu trước khi đo. Python
đặt "Readability counts" làm giá trị cốt lõi.

**Áp dụng vào project này:** Định dạng output chuẩn mỗi agent đã yêu cầu
(mô tả → thông số → rationale → giả định cần verify) chính là áp dụng
"literate" cho tài liệu thiết kế: người đọc sau (dev, QA, economy team) phải
hiểu được TẠI SAO một công thức/tỷ lệ được chọn, không chỉ thấy con số trần.

## 7. Ước lượng bằng con số — Jeff Dean

Trước khi thiết kế, ước lượng nhanh trên giấy (back-of-the-envelope) về độ
trễ, băng thông, bộ nhớ. Thuộc các con số cơ bản (đọc RAM, đọc SSD, round-trip
mạng mất bao lâu...) để biết ngay thiết kế nào khả thi trước khi code.

**Áp dụng vào project này:** Tương đương trực tiếp ở đây là ước lượng
"back-of-the-envelope" cho số liệu game (giờ chơi để lên 1 cảnh giới, expected
cost để ra 1 item gacha, TTK giữa 2 cảnh giới liền kề) — cả 3 agent thiết kế
số liệu đều đã bắt buộc "luôn định lượng, không mơ hồ". Giữ chuẩn này: mọi
đề xuất hệ thống mới phải kèm ví dụ số ở ít nhất 2-3 mốc trước khi thảo luận
sâu hơn.

## 8. Code như nghệ thuật — Salvatore Sanfilippo "antirez"

Code có cá tính và có thẩm mỹ, không chỉ là công cụ vô hồn. Viết comment để
giải thích TẠI SAO, không phải chỉ làm gì (cái "làm gì" đã nằm trong code).
Dám bỏ bớt tính năng để giữ thiết kế gọn, thay vì ôm đồm mọi yêu cầu.

**Áp dụng vào project này:** Đây là nguyên tắc tự nhiên nhất cho `lore` —
`xianxia-narrative-writer` đã được yêu cầu giải thích lý do văn hóa/biểu
tượng đứng sau mỗi tên gọi, không dịch máy móc. Áp dụng thêm cho combat/
economy: dám cắt bớt motif/hệ thống (ví dụ bớt 1 loại tài nguyên, bớt 1
nhánh skill) nếu nó không phục vụ trải nghiệm cốt lõi, thay vì ôm đồm mọi ý
tưởng tu tiên có sẵn trên thị trường.

## 9. Quy ước thay cho cấu hình — David Heinemeier Hansson

Convention over configuration: theo quy ước chung thì không cần cấu hình
từng thứ một. Ưu tiên niềm vui và năng suất của developer, chọn giải pháp
đơn giản (ví dụ "majestic monolith") thay vì kiến trúc phức tạp chỉ vì đang
thịnh hành.

**Áp dụng vào project này:** Giữ đúng quy ước đường dẫn file đã định nghĩa
sẵn trong từng agent — ví dụ `lore/00-world-bible.md` … `lore/05-items-skills.md`,
`lore/quests/<ten-quest>.md`, `docs/combat/skills.md`, `docs/combat/damage-formula.md`,
`docs/combat/enemy-ai.md`, `docs/combat/balance-sheet.md`. Tạo file tài liệu
mới nên bám theo đúng quy ước này thay vì đặt tên/vị trí tùy ý mỗi lần, để
các agent tự tìm và đọc chéo tài liệu của nhau nhất quán.

**Cấu trúc folder cấp cao (chốt 2026-12-04, theo chuẩn tổ chức GDD
chuyên nghiệp — mỗi domain 1 folder riêng, có mục lục tổng):**
```
docs/
├── README.md          ← mục lục tổng, trỏ tới tất cả domain + tình trạng
├── progression/        ← cultivation-progression-designer (core loop, cảnh giới, exp curve)
├── combat/              ← combat-designer (skill, damage, AI, bảng chỉ số, balance)
└── economy/            ← game-economy-designer (tài nguyên, gacha, IAP/VIP)
lore/                    ← xianxia-narrative-writer (thế giới quan, tên gọi, cốt truyện, quest)
```
**Lưu ý đặt tên:** KHÔNG dùng `docs/gdd/` cho 1 domain cụ thể — "GDD" là tên
gọi của TOÀN BỘ tài liệu thiết kế (progression + combat + economy + lore đều
là GDD), không phải tên riêng của 1 folder. Domain tiến độ/cảnh giới dùng tên
`docs/progression/`. Folder mới (`docs/content/`, `docs/ux/`, `lore/quests/`)
chỉ tạo khi có file thật đầu tiên, không tạo trước rỗng.
