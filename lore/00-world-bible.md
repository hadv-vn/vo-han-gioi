# Thế Giới Quan Tổng Quan (World Bible)

> Chủ sở hữu tài liệu: `xianxia-narrative-writer` (lore/narrative).
> Phạm vi file này: thế giới quan nền + lore 8 Giới (world tiers) + khái niệm "độ kiếp / phi thăng".
> **Neo vào GDD:** `docs/progression/core-loop-and-realms.md` (chủ: `cultivation-progression-designer`).
> File này **chỉ viết lore/tên gọi/ý nghĩa**, KHÔNG định nghĩa số liệu gameplay (số cảnh giới,
> exp, tỉ lệ đột phá, stat... đều thuộc Game Designer / Combat / Economy).
>
> **Trạng thái:** đã phủ **tên 8 Giới + path Luyện Khí** (path build trước nhất theo Roadmap
> GDD). 3 path còn lại (Luyện Thể / Ma Pháp / Dị Nhân) đặt tên ở lượt sau.
> **Cập nhật 2026-11-28:** founder mở rộng từ 5 → **8 Giới** (thêm Phàm Giới R0 ở đầu; Hồng
> Mông Giới R21–24 và Bản Nguyên Giới R25+ ở đỉnh; Hỗn Độn Giới được chốt khoảng R17–20, thôi
> giữ vai trò frontier — vai trò đó chuyển sang Bản Nguyên Giới).

---

## 1. Thế giới quan nền

Thế giới của game là một **vũ trụ tu hành phân tầng**: sinh linh từ phàm thai có thể, qua
tu luyện, dần tước bỏ phàm chất mà nâng mình lên những **tầng trời (Giới)** ngày một cao
và tinh khiết hơn. Đây là nơi **xianxia (tu tiên Đông phương) giao thoa với huyền ảo
phương Tây** — linh khí Đạo gia, ma pháp nguyên tố, huyết mạch dị nhân cùng tồn tại dưới
một bầu trời.

Trục triết lý xuyên suốt:

- **Thiên Đạo & nhân quả.** Trên tất cả các Giới là một trật tự tối cao — **Thiên Đạo** —
  vận hành theo quy luật nhân quả, cân bằng, tuần hoàn. Tu sĩ càng mạnh càng "nghịch" lại
  phàm mệnh, nên mỗi lần vượt bậc lớn Thiên Đạo đều giáng **kiếp** để sàng lọc (xem mục Độ Kiếp).
- **Khí vận & Cơ Duyên.** Không phải cứ khổ luyện là thành. Giữa trời đất có một dòng
  "vận số" vô hình — **Cơ Duyên** — quyết định kẻ gặp kỳ ngộ, người lỡ cơ hội. Đây là lý do
  hai tu sĩ cùng căn cơ mà thành tựu khác nhau. (Lore chi tiết: `lore/01-realms-lore.md`.)
- **Siêu thoát & quy nguyên.** Đích đến của mọi con đường là thoát khỏi luân hồi - tuế nguyệt,
  **ngược dòng về cội nguồn tối hậu — Bản Nguyên** (suối nguồn của đại đạo, nơi mọi Đạo quy về).
  Càng lên cao thế giới càng "nguyên thủy" hơn: từ trật tự (Thần) → hỗn mang (Hỗn Độn) → mù
  sương trước hỗn mang (Hồng Mông) → suối nguồn (Bản Nguyên). Tu luyện là hành trình "ngược về
  trước mọi khởi đầu".

### Cấu trúc không gian: Tám Giới xếp chồng

Thế giới chia thành **tám Giới** (tám tầng thế giới) xếp chồng từ thấp lên cao — từ nhân gian
phàm tục tới suối nguồn đại đạo:

**Phàm Giới (R0, tiền tu luyện) → Tu Chân → Linh → Tiên → Thần → Hỗn Độn → Hồng Mông → Bản Nguyên.**

Mỗi Giới là một "bầu trời" riêng với mật độ linh khí, quy luật và sinh linh khác nhau; **Giới
càng cao, linh khí càng đậm, quy luật thiên địa càng gần cội nguồn**, nên tu sĩ ở đó mạnh hơn
hẳn tầng dưới. Sinh linh **không thể bước lên Giới cao hơn khi tu vi chưa đủ** — ranh giới giữa
hai Giới được Thiên Đạo niêm phong, chỉ mở qua nghi thức **Độ Kiếp / Phi Thăng** (riêng cửa đầu
Phàm→Tu Chân là nghi thức **Khai Mở Linh Căn**, không phải một trận kiếp).

> Ánh xạ gameplay (từ GDD, chỉ để tham chiếu — KHÔNG phải nội dung lore): mỗi Giới là một
> map/world lớn, mở khoá theo khoảng cảnh giới; **6 cổng phi thăng** nằm giữa 7 Giới tu luyện
> (Tu Chân → Bản Nguyên) + **1 cổng khai linh onboarding** (Phàm → Tu Chân). Số cảnh giới mỗi
> Giới là tham số data-driven do Game Designer chỉnh.

---

## 2. Tám Giới (World Tiers) — tên chính thức & lore

> Tên tạm trong GDD được **giữ nguyên** (đều là thuật ngữ Đạo gia chuẩn, không cần đổi), có
> bổ sung ý nghĩa Hán-Việt + lore mỗi Giới. Dưới mỗi Giới ghi "cư dân path Luyện Khí" tức
> các cảnh giới Luyện Khí rơi vào Giới đó (tên đầy đủ ở `lore/01-realms-lore.md`).

### Phàm Giới (凡界) — Giới 0 (tiền tu luyện / pre-cultivation)
- Ý nghĩa Hán-Việt: *Phàm* = phàm tục, người thường → "cõi nhân gian của kẻ chưa biết tu luyện".
- Lore: Nhân gian trần tục — thành quách, ruộng đồng, vương triều phàm nhân — nơi tuyệt đại đa
  số sinh linh sống trọn một kiếp người mà không hề biết "tu luyện" là gì. Linh khí loãng nhất,
  sinh - lão - bệnh - tử trói buộc vạn vật. Nhưng giữa bụi trần này, một số ít kẻ mang linh căn
  ẩn giấu — chỉ cần một **cơ duyên khai mở** là đặt chân lên đạo đồ. Đây là điểm khởi của mọi huyền thoại.
- Đặc trưng (gameplay lore): **map tutorial/onboarding**; nhân vật còn là người thường, chưa có
  cảnh giới tu luyện thật; kết thúc bằng nghi thức **Khai Mở Linh Căn** dẫn vào Luyện Khí.
- Các mốc "R0" (pre-cultivation, ngắn — chỉ để onboarding, nằm NGOÀI ladder path):
  - **Phàm Thể (凡體)** — thân phàm tục chưa cảm được linh khí; bước dạy thao tác cơ bản (di
    chuyển, sinh tồn, nhận nhiệm vụ đầu).
  - **Khai Linh (開靈)** — *Khai* = mở, *Linh* = linh căn → "khai mở linh căn". Một kỳ ngộ (gặp
    dị nhân điểm hóa, nuốt linh vật, hoặc cảm ứng cổ truyền thừa) đánh thức linh căn ẩn giấu;
    lần đầu dẫn linh khí nhập thể — khoảnh khắc "phàm nhân hóa tu sĩ", chuyển thẳng sang **Luyện
    Khí tầng 1 (Tu Chân Giới)**.

### Tu Chân Giới (修真界) — Giới 1
- Ý nghĩa Hán-Việt: *Tu* = tu sửa, *Chân* = chân thật/bản nguyên → "cõi tu sửa về bản chân".
- Lore: Tầng thấp nhất, cũng là cõi đông đúc nhất — nơi phàm nhân chen chúc tiên nhân, tông
  môn mọc như rừng, linh khí mỏng nên phải tranh đoạt động phủ - linh mạch mà tu. Đây là "cái
  nôi": mọi đại năng đều khởi bước từ bụi trần nơi này. Trời ở đây thấp, kiếp số nhẹ, nhưng
  đạo tâm bị thử thách bởi dục vọng phàm trần nhiều hơn cả.
- Đặc trưng: đại lục rộng, tài nguyên khan hiếm, chính - tà - yêu - ma tạp cư; là map khởi đầu.
- Cư dân path Luyện Khí: Luyện Khí → Nguyên Anh (xem file 01).

### Linh Giới (靈界) — Giới 2
- Ý nghĩa Hán-Việt: *Linh* = linh khí/linh tính → "cõi của linh khí thuần đậm".
- Lore: Vượt lên khỏi phàm trần, Linh Giới là nơi linh khí đậm đặc thành sương, sông núi đều
  có linh tính, dược thảo - linh thú ngàn năm là chuyện thường. Chỉ kẻ đã đạp vỡ phàm thai
  (từ Hóa Thần trở lên) mới trụ nổi áp lực linh khí nơi đây. Đây là bản lề giữa "người" và
  "tiên": bước vào Linh Giới là chính thức rời khỏi hàng ngũ phàm tu.
- Đặc trưng: linh mạch dồi dào, bí cảnh thượng cổ, thế lực lớn phân chia lãnh địa; là nơi
  **khai mở các con đường tu luyện khác** (Ma Pháp, Dị Nhân — theo GDD).
- Cư dân path Luyện Khí: Hóa Thần → Đại Thừa.

### Tiên Giới (仙界) — Giới 3
- Ý nghĩa Hán-Việt: *Tiên* = thần tiên, kẻ trường sinh thoát tục → "cõi trường sinh của tiên nhân".
- Lore: Cõi của những kẻ đã thoát vòng sinh tử phàm trần — thọ cùng trời đất, dạo chơi chín
  tầng mây. Nơi đây có **Thiên Đình, tiên cung, tiên lộ**; một hạt bụi cũng nhuốm tiên vận.
  Nhưng trường sinh không phải vô tận: trên Tiên vẫn có Thần, và Thiên Đạo vẫn giáng tiên
  kiếp lên kẻ muốn tiến xa hơn.
- Đặc trưng: phẩm trật tiên ban rõ ràng, luật lệ Thiên Đình, tài nguyên tiên phẩm; late-game.
- Cư dân path Luyện Khí: Chân Tiên → Thái Ất.

### Thần Giới (神界) — Giới 4
- Ý nghĩa Hán-Việt: *Thần* = thần linh nắm giữ quyền năng/quy luật → "cõi của thần linh chưởng quản đại đạo".
- Lore: Trên cả tiên, Thần Giới là nơi cư ngụ của những tồn tại **nắm trong tay một phần quy
  luật thiên địa** — thần của lôi, của hỏa, của sinh tử. Ở đây sức mạnh không còn đo bằng pháp
  lực mà bằng "quyền năng đại đạo" mình chưởng quản. Đây là đỉnh của trật tự có thể phân định
  — endgame của thế giới hữu hình.
- Đặc trưng: lãnh vực (domain) thần quyền, chiến tranh thần hệ, di tích đại đạo; endgame tier.
- Cư dân path Luyện Khí: Thần Nhân → Thần Tôn.

### Hỗn Độn Giới (混沌界) — Giới 5
- Ý nghĩa Hán-Việt: *Hỗn Độn* = trạng thái hỗn mang nơi vạn vật vón thành một khối rối chưa
  phân → "cõi hỗn mang, nơi trật tự tan rã".
- Lore: Vượt khỏi Thần Giới là bước ra ngoài mọi trật tự. Hỗn Độn Giới là biển hỗn mang nơi
  quy luật của bốn Giới dưới tan chảy vào nhau — sáng và tối, sinh và diệt quấn thành một khối.
  Kẻ trụ được ở đây không còn dựa vào "đạo đã phân" mà phải tự lấy thân làm trụ giữa cơn hồng
  thủy quy luật. Đây là **endgame sâu**, nhưng CHƯA phải cội nguồn — trên hỗn mang vẫn còn tầng
  nguyên thủy cổ xưa hơn.
- Đặc trưng: quy luật bất định, địa hình trôi nổi - biến đổi, nguy cơ và cơ duyên cùng cực;
  endgame sâu (map 5). **Không còn là frontier mở vô hạn** (vai trò đó đã chuyển sang Bản Nguyên Giới).
- Cư dân path Luyện Khí: Hỗn Nguyên → Huyền Hoàng (R17–R20).

### Hồng Mông Giới (鴻蒙界) — Giới 6
- Ý nghĩa Hán-Việt: *Hồng Mông* = làn hơi/mù sương nguyên thủy mịt mờ có trước cả khi hỗn mang
  thành hình → "cõi mù sương nguyên thủy, cổ xưa hơn cả hỗn độn".
- Lore: Nếu Hỗn Độn là khối hỗn mang ĐÃ vón, thì Hồng Mông là **làn hơi nguyên thủy trước đó
  một bậc** — khi ngay cả "hỗn độn" cũng chưa thành hình, chỉ có một biển mù sương mịt mờ, tịch
  mịch, không âm không thanh, không trên không dưới. Đây là ký ức xưa nhất của vũ trụ; bước vào
  Hồng Mông là ngược dòng thời gian của chính đại đạo. **Phân biệt rõ với Hỗn Độn:** Hỗn Độn =
  hỗn mang động, đã vón thành khối rối; Hồng Mông = hơi sương tĩnh, CHƯA vón, cổ xưa và lặng lẽ hơn.
- Đặc trưng: tĩnh mịch nguyên thủy, pháp tắc gần như "trống không", thử thách nặng về đạo tâm/ngộ
  tính; endgame tối hậu (map 6).
- Cư dân path Luyện Khí: Hồng Mông → Vô Cực (R21–R24).

### Bản Nguyên Giới (本源界) — Giới 7
- Ý nghĩa Hán-Việt: *Bản* = gốc rễ, *Nguyên* = nguồn cội → "cõi cội nguồn tối hậu, nơi mọi Đạo quy về".
- Lore: Tận cùng của mọi ngược dòng. Bản Nguyên là **suối nguồn của đại đạo** — nơi Vô Cực,
  Thái Cực, hỗn độn, hồng mông và cả vạn Giới hữu hình đều từ đó chảy ra. Không còn "tầng trời
  cao hơn" theo nghĩa thông thường; ở đây tu sĩ không *leo lên* mà *lặn sâu* vào chính cội
  nguồn, mỗi bước là một ngụm từ suối "Đạo chưa có tên". Vì Đạo vô cùng, cội nguồn cũng vô tận.
- Đặc trưng (gameplay lore): **live frontier MỚI** (thay vai trò trước của Hỗn Độn) — không bao
  giờ "đóng"; mỗi bản cập nhật khơi thêm một mạch nguồn mới. Đây là lý do tường thuật để người
  chơi đầu bảng luôn có "tầng kế" để lặn sâu.
- Cư dân path Luyện Khí: Bản Nguyên → (mở rộng vô hạn theo update; quy tắc đặt tên ở `lore/01-realms-lore.md`).

---

## 3. Độ Kiếp & Phi Thăng (ranh giới giữa các Giới)

- Ý nghĩa Hán-Việt: *Độ* = vượt qua, *Kiếp* = tai kiếp do Thiên Đạo giáng → "vượt qua kiếp
  nạn"; *Phi Thăng* = bay vút lên (Giới cao hơn).
- Lore: Mỗi khi một tu sĩ tu tới trần của một Giới và muốn bước lên Giới kế, Thiên Đạo cảm
  ứng "có kẻ nghịch mệnh vượt tầng" và giáng xuống một trận **đại kiếp** (lôi kiếp, tâm ma
  kiếp, nghiệp kiếp...) để sàng lọc. Vượt qua thì thân - đạo được rửa sạch phàm chất của Giới
  cũ, **thăng lên Giới mới** với một thân khinh khoái, tu vi tiến vượt; bại thì đạo cơ tổn
  thương. Đây là **cao trào lớn nhất của hành trình dài hạn** — thay cho cơ chế "chuyển sinh"
  mà founder đã bỏ.
- Vị trí (từ GDD, cập nhật 8 Giới): **6 cổng độ kiếp** giữa 7 Giới tu luyện — Tu Chân→Linh,
  Linh→Tiên, Tiên→Thần, Thần→Hỗn Độn, Hỗn Độn→Hồng Mông, Hồng Mông→Bản Nguyên. Riêng
  **Phàm→Tu Chân KHÔNG phải một trận kiếp** mà là nghi thức **Khai Mở Linh Căn** (onboarding —
  đánh thức linh căn, không phải vượt tai kiếp).
- Khung tường thuật đề xuất: mỗi cổng độ kiếp có **tên kiếp riêng** mang màu sắc của Giới mình
  sắp rời. Càng lên cao, kiếp càng nghiêng từ "lôi hỏa bên ngoài" sang "đạo tâm/bản ngã bên
  trong". Ví dụ định hướng (tên chi tiết để lượt lore sau):
  - Tu Chân→Linh: *Tâm Ma Kiếp* — buông dục vọng phàm trần.
  - Linh→Tiên: *Tiên Lôi Kiếp* — tiên lôi rửa phàm thai.
  - Thần→Hỗn Độn: *Hỗn Độn Kiếp* — để trật tự cũ tan rã, chịu nổi vô pháp vô thiên.
  - Hồng Mông→Bản Nguyên (cổng cuối): *Quy Nguyên Kiếp* — buông bỏ cả "bản ngã" sau cùng để
    hòa vào cội nguồn.

---

## Changelog
- 2026-11-28: Khởi tạo world-bible. Viết thế giới quan nền (Thiên Đạo/nhân quả/Cơ Duyên/siêu
  thoát), đặt lore + ý nghĩa Hán-Việt cho 5 Giới (giữ nguyên tên tạm GDD vì đã chuẩn), và khái
  niệm Độ Kiếp/Phi Thăng cho các cổng chuyển Giới. Chưa đặt tên chi tiết từng cổng kiếp (để lượt sau).
- 2026-11-28: Mở rộng 5 → **8 Giới** theo cập nhật GDD (founder thêm 3 Giới). Thêm **Phàm Giới
  (凡界, Giới 0, tiền tu luyện)** + 2 mốc R0 (Phàm Thể, Khai Linh); **Hồng Mông Giới (鴻蒙界,
  Giới 6)** và **Bản Nguyên Giới (本源界, Giới 7, frontier mở vô hạn mới)**. Viết lại lore Hỗn
  Độn Giới (chốt khoảng R17–20, thôi vai trò frontier) và phân biệt rõ 3 khái niệm nguyên thủy:
  Hỗn Độn (hỗn mang đã vón) < Hồng Mông (mù sương chưa vón, cổ hơn) < Bản Nguyên (suối nguồn tối
  hậu). Cập nhật trục triết lý "siêu thoát → quy nguyên về Bản Nguyên", đổi "4 cổng độ kiếp" →
  6 cổng + 1 cổng Khai Linh onboarding, thêm định hướng tên kiếp mỗi cổng.
