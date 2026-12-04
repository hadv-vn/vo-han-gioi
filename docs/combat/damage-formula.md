# Combat — Công thức Sát thương & Scaling Chỉ số (Path LUYỆN KHÍ)

> Chủ sở hữu: `combat-designer`. Phạm vi: cơ chế & cân bằng **trong trận đấu theo lượt** cho path
> **Luyện Khí** (R1–R24 + frontier R25+). Neo vào GDD `docs/progression/core-loop-and-realms.md` (chủ
> `cultivation-progression-designer`) và lore `lore/01-realms-lore.md`.
>
> **⚠️ MỌI SỐ LÀ ILLUSTRATIVE — CẦN PLAYTEST.** Không lock vào code production trước khi playtest.
> Đúng tinh thần GDD: số để kiểm tra *hình dạng* đường cong, không phải số cuối.
>
> **Ranh giới (scope):**
> - Tôi NHẬN đường cong sức mạnh cảnh giới từ Game Designer làm **input cố định** (GDD: `M=3.2` exp,
>   `S=2.6` rate, 24 đại cảnh giới × 9 tầng + sâu→36). Tôi KHÔNG tự quyết đường cong tu luyện đó.
> - Tôi KHÔNG định giá trị kinh tế của linh lực/tài nguyên (đó là `game-economy-designer`); tôi chỉ
>   định nghĩa **linh lực là resource gameplay trong trận** (chi phí % / hồi phục / cooldown).
> - Chỉ thiết kế **Luyện Khí** ở round này (theo Roadmap GDD — khoá chặt path 1 trước).

---

## 0. Triết lý combat (quyết định nền, ảnh hưởng mọi công thức)

**Combat Luyện Khí là HIGH-VARIANCE, kịch tính (founder chốt 2026-11-29).** Founder chọn crit/variance
cao để combat "thú vị khi xem", chấp nhận rủi ro **lội ngược dòng** (yếu thắng mạnh) trong trận cân sức.
Hệ quả thiết kế (nhất quán xuyên tài liệu):

- Biến động mỗi đòn **±18%**, **Crit Rate base 18%**, **Crit DMG ×2.2** → outcome swingy, có cửa lật kèo.
- **Trận CÂN SỨC/gần cân sức giờ có upset rõ:** +1 tầng nhỏ → bên yếu vẫn thắng **~31%** (sim) → kịch tính.
- **Chênh cảnh giới LỚN vẫn áp chế:** +1 **đại cảnh giới** vẫn ~100% thắng (0% upset) — hierarchy xianxia
  được giữ (variance không đủ lật 1 bậc đại cảnh giới `Γ=1.40`). Drama nằm ở **trận gần cân sức**, không
  phá cấu trúc cảnh giới.
- **Độ khó encounter chỉnh bằng `τ`** (ngân sách stat địch, §5) — knob giờ **mượt hơn** nhờ variance cao
  (band 60–75% rộng hơn, bớt nhạy).

> Đánh đổi founder đã chấp nhận: high-variance làm **mờ nhẹ** chênh lệch ở trận sát sao (người cày hơn
> chút vẫn có thể thua vì xui). Đây là *chủ đích* (kịch tính > độ tin cậy tuyệt đối). Nếu sau playtest
> thấy "xui ức chế", lever đảo chiều là hạ crit/variance.

---

## 1. CB-1 + CB-2 — Scaling chỉ số theo cảnh giới (Power Level liên tục)

### Mô tả
Combat đọc một **Power Level liên tục** `PL` từ (đại cảnh giới `R`, tầng `t`), KHÔNG đọc rời rạc từng
đại cảnh giới. Nhờ vậy **9 tầng nhỏ tạo bước tăng chỉ số MƯỢT** giữa 2 power tier (trả lời CB-2: tầng
nhỏ CÓ cảm giác mạnh lên, không chỉ là mốc exp), và đại cảnh giới là bước nhảy lớn (trả lời CB-1).

```
PL(R, t) = (R − 1) + (t − 1) / T_chuẩn        // T_chuẩn = 9 (Luyện Khí)
                                              // mỗi đại cảnh giới = 1.0 đơn vị PL
                                              // mỗi tầng nhỏ   = 1/9 đơn vị PL
Stat(R, t) = Stat_base × Γ ^ PL(R, t)         // Γ = hệ số nhân/đại cảnh giới
```

- Tầng sâu/Cực Cảnh (t = 10…36): dùng **cùng** công thức, `PL` kéo dài > (R−1)+8/9 — tự nhiên liền mạch.
- **Tại sao scale-invariant quan trọng:** vì `Stat = base × Γ^PL`, tỉ lệ stat giữa 2 đối thủ chỉ phụ
  thuộc **ΔPL** chứ không phụ thuộc R tuyệt đối → combat "nhịp" giống nhau ở R1 và R24 (đã kiểm chứng
  bằng sim: TTK ≈ 8.8 round ở cả R1/R8/R16/R24 khi cân sức — xem `balance-sheet.md`). Combat KHÔNG
  phẳng hoá và KHÔNG nổ tung ở cảnh giới cao.

### Thông số cụ thể (illustrative)

| Chỉ số | Base (R1 t1, PL=0) | Hệ số scale / đại cảnh giới | Ghi chú |
|---|---|---|---|
| **HP** (Sinh Lực) | 1 000 | `Γ = 1.40` | chịu sát thương |
| **ATK** (Linh Công) | 100 | `Γ = 1.40` | sát thương kỹ năng — stat chủ lực Luyện Khí |
| **DEF** (Linh Kháng) | 50 | `Γ = 1.40` | giảm sát thương qua DR (§2) |
| **MP** (Linh Lực tối đa) | 100 | `Γ = 1.40` | tài nguyên skill (§ skills.md) |
| **SPD** (Thân Pháp) | 100 | `Γ_spd = 1.05` | thứ tự lượt; scale CHẬM (không để magnitude SPD nổ) |
| **ACC / DODGE** | 100 / 100 | `Γ_acc = 1.05` | chính xác / né (§3); scale chậm |
| **Crit rate** | 18 % | — (từ trang bị) | §4 (high-variance) |
| **Crit DMG** | +120 % (×2.2) | — (từ trang bị) | §4 (high-variance) |

> **Chọn `Γ = 1.40` (không phải `M=3.2`):** M=3.2 là chi phí *exp* để lên cảnh giới, KHÔNG phải sức
> mạnh. Nếu cho combat scale 3.2×/cảnh giới thì 3.2^23 ≈ 10^11 → cảnh giới thấp gây **0 sát thương** lên
> cảnh giới cao (vô dụng tuyệt đối — vi phạm nguyên tắc). `Γ=1.40` cho: (a) số vẫn "to" đã mắt idle
> (R24 ≈ 2 300× R1); (b) +1 đại cảnh giới = áp chế rõ (sim: 100% thắng) đúng xianxia; (c) cảnh giới
> thấp vẫn gây sát thương *có nghĩa* lên 1–2 bậc trên (không về 0). "Cảm giác mạnh lên" khớp nhịp idle
> không phải bằng magnitude bằng M, mà bằng việc **mỗi tầng/mỗi đại cảnh giới đều vượt rõ địch cùng mốc**.

### Bước tăng mượt của 9 tầng (minh hoạ ATK trong 1 đại cảnh giới)
Mỗi tầng nhân `Γ^(1/9) = 1.40^(1/9) ≈ 1.0381` (**+3.81 %/tầng**), tổng 9 tầng = ×1.40.

| Tầng t | 1 | 3 | 5 | 7 | 9 (Viên Mãn) |
|---|---|---|---|---|---|
| Hệ số so với t1 | 1.000 | 1.078 | 1.163 | 1.254 | 1.353 |

→ Lên t9 trong cùng đại cảnh giới ≈ +35 % ATK so với t1: tầng nhỏ "có cảm giác" rõ, mà không nhảy vọt.
Đột phá sang đại cảnh giới kế (t9 → (R+1) t1): hệ số từ 1.353 → 1.400 (bước liền mạch), **drama của đột
phá đến từ nghi thức + rủi ro tẩu hoả + mở skill mới** (xem skills.md), không từ cú snap stat đột ngột.

---

## 2. Công thức sát thương

```
SátThương = ATK × SkillCoef
          × (1 − DR)                       // phòng thủ (diminishing)
          × ElemMult                       // ngũ hành (§6)
          × CritMult                       // chí mạng (§4)
          × Variance                       // biến động ±10%

DR (Damage Reduction) = DEF_def / ( DEF_def + C_K × DEF_ref(PL_att) )
  DEF_ref(PL) = DEF_base × Γ^PL            // "mốc DEF chuẩn" của cảnh giới người TẤN CÔNG
  C_K = 2.0
Variance ~ Uniform(0.82, 1.18)          // ±18% (high-variance, founder 2026-11-29)
```

### Vì sao dùng DR theo tỉ lệ (diminishing) thay vì trừ thẳng
- **Trừ thẳng** (`dmg − DEF`) ở game scale mũ sẽ khiến sát thương về **âm/0** khi DEF cảnh giới cao →
  cảnh giới thấp vô dụng tuyệt đối. Loại.
- **DR = DEF/(DEF + K)** luôn ∈ (0,1), không bao giờ về 0. `K = C_K × DEF_ref(PL_att)` **scale theo
  cảnh giới NGƯỜI TẤN CÔNG** → tại trận cân sức, DR = hằng số:
  `DR = DEF_ref/(DEF_ref + 2·DEF_ref) = 1/3 ≈ 33.3%` ở MỌI cảnh giới (giữ nhịp ổn định).
- Khi tấn công đối thủ **cao cảnh giới hơn** (DEF_def lớn hơn so với mốc của mình): DR của họ tăng →
  mình xuyên kém hơn (đúng: cảnh giới thấp đánh cảnh giới cao bị "chặn"). Khi mình **cao hơn**: DR của
  địch giảm → mình xuyên mạnh hơn. Đây là một phần cơ chế áp chế cảnh giới, định lượng rõ:

| Chênh cảnh giới attacker vs defender | DR của defender | Diễn giải |
|---|---|---|
| Cân (ΔR=0) | 33.3 % | nhịp chuẩn |
| Attacker thấp hơn 1 đại cảnh giới | 41.2 % | đánh lên: bị chặn thêm |
| Attacker cao hơn 1 đại cảnh giới | 26.3 % | đè xuống: xuyên tốt hơn |

### Ví dụ số (R8 t1, ATK = 100 × 1.40^7 ≈ 1 054; dùng skill Nuke coef 3.0)
- Đối thủ cân sức DEF = 50 × 1.40^7 ≈ 527, DEF_ref attacker = 527 → DR = 1/3.
- Raw = 1 054 × 3.0 = 3 162 → sau DR = 3 162 × 0.667 = **2 108** → ElemMult/Crit/Variance áp tiếp.
- Cùng công thức ở R1 t1 (ATK 100): Raw 300 → sau DR 200. Tỉ lệ sát thương/HP y hệt (HP cũng ×1.40^7)
  → **TTK không đổi theo cảnh giới** (đã kiểm chứng).

---

## 3. Né tránh / Chính xác (dodge / accuracy)

```
HitChance = clamp( 0.90 + 0.5 × (ACC_att − DODGE_def)/(ACC_att + DODGE_def),  0.55,  0.99 )
```

- Trận cân sức (ACC = DODGE): **90 %** trúng (có "hụt" nhẹ tạo nhịp, không bực bội).
- **Sàn 55 %** (không bao giờ miss ≥45% — chống ức chế) và **trần 99 %** (luôn có ~1% hụt — tránh cảm
  giác "chắc chắn tuyệt đối"). ACC/DODGE scale chậm (`Γ_acc=1.05`) → cảnh giới cao né/chính xác hơn
  nhẹ, cộng thêm vào áp chế cảnh giới nhưng không phải yếu tố chính.

---

## 4. Chí mạng (Critical)

| Thông số | Giá trị (HIGH-VARIANCE, founder 2026-11-29) | Ghi chú |
|---|---|---|
| Crit rate cơ bản | **18 %** (was 5 %) | tăng qua trang bị/buff |
| Crit DMG cơ bản | **+120 % (×2.2)** (was ×1.5) | tăng qua trang bị |
| **Quy tắc crit rate > 100 %** | phần vượt chuyển **+2 % Crit DMG / 1 % crit thừa** | tránh crit rate "vô nghĩa" khi vượt trần |
| Crit rate hiệu dụng | cap **100 %** | — |
| Crit DMG | trần mềm **×3.0** từ trang bị cuối game | — |

- **Chủ đích high-variance:** crit 18% ×2.2 tạo "cửa lật kèo" — một chuỗi crit may mắn đủ để bên yếu
  hơn (trong phạm vi gần cân sức) đảo kèo. Founder chọn đánh đổi này cho **kịch tính**.
- Crit ảnh hưởng **đối xứng** cả 2 phía → KHÔNG tự phá scaling cảnh giới ở chênh LỚN: sim xác nhận +1
  đại cảnh giới vẫn ~100% (variance không đủ lật `Γ=1.40`). Upset chỉ sống ở **trận gần cân sức** (+1
  tầng → ~31% upset). Tức high-variance làm trận sát sao thú vị mà **không** phá áp chế cảnh giới.
- **Cảnh báo cân bằng (đã chấp nhận):** nếu đẩy Crit DMG lên quá cao (×3+) sẽ bắt đầu phẳng hoá cả chênh
  ~nửa đại cảnh giới → giữ trần mềm ×3.0.

---

## 5. `τ` — Knob độ khó encounter (độc lập cảnh giới)

Vì chênh cảnh giới là bất đối xứng **brutal** (không dùng để tinh chỉnh độ khó), độ khó của một ải thí
luyện được chỉnh bằng **hệ số ngân sách stat `τ`** nhân vào HP & ATK của địch *ở CÙNG cảnh giới người
chơi*:

```
Stat_địch = Stat_base × Γ^PL_người_chơi × τ
```

| Mục đích encounter | `τ` đề xuất | Win-rate người chơi (sim R8, high-variance) |
|---|---|---|
| Farm (dễ, lướt nhanh) | 0.80 | ~93 % |
| **Thí luyện thường / first-clear "khó mà làm được"** | **0.90–0.94** | **~65–76 %** (band mục tiêu) |
| Mirror/thử thách cân sức | 1.00 | ~50 % |
| **Tinh anh (elite)** | 1.10 | ~25 % (cần build/ngũ hành đúng) |
| **Boss** (kèm cơ chế pha — xem enemy-ai.md) | 1.20–1.30 (+ pha) | ~3–11 %, cần chiến thuật |

> Sau khi tăng variance, knob `τ` **mượt hơn** (bớt nhạy): band 60–75% rơi vào `τ ≈ 0.90–0.94` (rộng hơn
> mức low-variance cũ ~0.95). Designer dùng `τ` đặt cảm giác khó từng ải — KHÔNG ép người chơi đánh địch
> *cao cảnh giới hơn* (vẫn 100% thua, chặn tiến độ). Câu trả lời cốt lõi CB-3/CB-4 (xem skills.md §gate).

---

## 6. Ngũ hành tương sinh / tương khắc (áp cho skill Luyện Khí)

- Mỗi skill Luyện Khí mang **1 hệ**: Kim / Mộc / Thuỷ / Hoả / Thổ (hoặc "vô hệ" cho võ kỹ thuần).
- **Tương khắc** (áp cho SÁT THƯƠNG): Kim→Mộc→Thổ→Thuỷ→Hoả→Kim.
  - Att khắc Def → `ElemMult = 1.10` (+10 %).
  - Att bị khắc (Def khắc Att) → `ElemMult = 0.90` (−10 %).
  - Trung tính → `1.00`.
- **Tương sinh** (Mộc→Hoả→Thổ→Kim→Thuỷ→Mộc): KHÔNG dùng cho sát thương trực tiếp. Áp cho **hiệu quả
  hỗ trợ/hồi phục giữa đồng minh**: nếu nguồn buff/heal thuộc hệ *sinh ra* hệ của mục tiêu → +10 %
  potency hồi phục/shield. (Chỉ liên quan khi có đội hình nhiều nhân vật — ghi sẵn, dùng về sau.)

### Vì sao chỉ ±10 % (dưới trần ±25 % của chuẩn nội bộ)
Với high-variance mới, ±10% ở mirror tuyệt đối cho **~76.5 %** thắng (trước đây low-variance là ~91%) —
variance cao đã tự "mềm hoá" ngũ hành thành **lớp chiến thuật mạnh nhưng không auto-win**. Giữ ±10%
(dưới trần ±25%). Trong PvE người chơi thường đã vượt stat (τ<1) → ngũ hành là bonus tăng tốc + lật kèo.

> **Cờ cho tương lai (PvP):** mirror-counter ~76.5% vẫn là lợi thế lớn nhưng không còn "auto-win" như
> trước. Nếu thêm PvP, cân nhắc vẫn ổn ở mức này hoặc hạ nhẹ. Ghi nhận, chưa xử lý ở round PvE-only.

---

## 7. CB-7 — Cơ Duyên map vào chỉ số combat nào

> GDD (ASSUMP-4): `ActualBonus = Min(e) + CoDuyen_roll × (Max(e) − Min(e))`, `Max(e)=120%×(e/27)^0.8`,
> `Min(e)=0.4×Max(e)`. Progression định nghĩa **range %**; tôi map sang **chỉ số combat**.

**Quyết định map (để "cảm nhận được rõ" theo CB-7):**

```
ATK_final = ATK × (1 + ActualBonus)          // TOÀN BỘ ActualBonus đổ vào ATK (headline, thấy rõ qua số dmg)
HP_final  = HP  × (1 + 0.3 × ActualBonus)     // 30% để không thành "pháp sư giấy"
DEF_final = DEF × (1 + 0.3 × ActualBonus)
```

- **Đổ headline vào ATK** vì Luyện Khí = sát thương kỹ năng; người chơi *thấy ngay* số damage nhảy vọt
  khi Cơ Duyên cao — đúng yêu cầu "không chỉ là số ẩn". HP/DEF chỉ +0.3× để nhân vật nén Cực Cảnh vẫn
  hơi "glass cannon" (đánh đổi đúng chất liều lĩnh).
- **Cảm nhận định lượng (sim R8 high-variance, vs hình nộm cân sức):** min roll (ActualBonus 48%) → TTK
  ~6.0 round; max roll (120%) → TTK ~3.6 round. Chênh **~1.7× tốc độ giết** giữa Nghịch Duyên và Kỳ Ngộ
  — *rõ ràng cảm nhận được* mà không khiến bất tử (HP chỉ +0.3×).

### ⚠️ Outlier / cờ đỏ phát hiện (cần founder + progression xác nhận)
`Max=120% → ATK ×2.20`, lớn hơn 1 bước đại cảnh giới (`Γ=1.40`). Sim (high-variance mới): **cực cảnh R5
roll Kỳ Ngộ (120%) thắng R6 tầng-9 thường 74.6 %** (trước đây low-variance: 86.8%) → một cú roll cao vẫn
**đảo ngược ~1 đại cảnh giới về mặt công**, nhưng R6 giờ phản kèo được ~25% nhờ variance.
- Đây **đúng chủ đích GDD** ("hậu phát tiên chí" + rủi ro tẩu hoả 75% ở cực cảnh) — tích sâu + may mắn
  xứng đáng mạnh. **Founder sẽ quyết sau khi xem `character-stats.md`** (yêu cầu 2026-11-29). Dữ liệu mới
  74.6% đã sẵn để tham khảo.
- Nếu muốn giới hạn inversion **< 1 đại cảnh giới**: hoặc (a) chia bonus mềm hơn — ATK 65% / HP+DEF 35%
  (tôi điều chỉnh được), hoặc (b) progression hạ `Bonus_max` xuống ~80–90%. **Thuộc ranh giới
  progression/founder** — xem phần "Ngoài phạm vi" ở `balance-sheet.md`.

---

## 8. Ngoài phạm vi (round này)
- **CB-6 (Dị Nhân)** và **CB-8 (tổ hợp multi-path)**: CHƯA thiết kế (Roadmap build Luyện Khí trước). Đã
  đọc & ghi nhận; sẽ xử lý khi path tương ứng được build. Placeholder ghi tại `balance-sheet.md §Ngoài phạm vi`.
- **Giá trị kinh tế** của linh lực/tài nguyên, giá trị thưởng thí luyện/first-clear → `game-economy-designer`.
- **Đường cong exp/rate/số cảnh giới** → `cultivation-progression-designer` (tôi chỉ nhận làm input).
