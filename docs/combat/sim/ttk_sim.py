#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TTK / balance simulation — path LUYEN KHI (Combat Designer).
Toan bo so la ILLUSTRATIVE (can playtest). Khong lock vao code production.

Muc tieu:
  1. Xac nhan cong thuc scaling stat (Gamma^PL) tao combat "nhip dep" o moi
     moc c:  R1, R8, R16, R24  (TTK trong band choi duoc, khong 1-shot/slog).
  2. Do do thong tri (win-rate) theo cac khoang chenh: +1 tang, +nua dai canh
     gioi, +1 dai canh gioi, +2 dai canh gioi  -> xac nhan ladder phan anh dung
     suc manh canh gioi (khong phang hoa, khong triet tieu).
  3. Do bien do Co Duyen (CB-7): ActualBonus thap vs cao -> "cam nhan duoc"
     trong combat ma khong pha balance.

Mo hinh combat: turn-based, 2 phe, moi round ca 2 hanh dong theo thu tu SPD.
"""

import random
import statistics

# ----------------------------------------------------------------------------
# HE SO GOC (illustrative) — path Luyen Khi
# ----------------------------------------------------------------------------
HP0, ATK0, DEF0, SPD0, MP0 = 1000.0, 100.0, 50.0, 100.0, 100.0
GAMMA = 1.40        # he so nhan chi so chinh (HP/ATK/DEF) moi DAI canh gioi
GAMMA_SPD = 1.05    # SPD scale cham (turn-order, khong phai magnitude)
GAMMA_ACC = 1.05    # ACC/DODGE scale cham
C_K = 2.0           # he so mau DR: DR = DEF_def/(DEF_def + C_K*DEF_ref(attacker))
# --- HIGH-VARIANCE (founder chon "crit/variance cho kich tinh", 2026-11-27) ---
CRIT_BASE = 0.18          # was 0.05
CRITDMG = 2.20            # was 1.50  (+120%)
VAR_LO, VAR_HI = 0.82, 1.18   # was 0.90/1.10  (+/-18%)
HIT_FLOOR, HIT_CEIL = 0.55, 0.99
ACC0, DODGE0 = 100.0, 100.0

NGU_HANH = ["Kim", "Moc", "Thuy", "Hoa", "Tho"]
# Tuong khac: Kim>Moc, Moc>Tho, Tho>Thuy, Thuy>Hoa, Hoa>Kim
KHAC = {"Kim": "Moc", "Moc": "Tho", "Tho": "Thuy", "Thuy": "Hoa", "Hoa": "Kim"}
ELEM_ADV, ELEM_DIS, ELEM_NEU = 1.10, 0.90, 1.00   # khac he +/-10% (duoi tran +/-25%)


def PL(R, t):
    """Power Level lien tuc: moi dai canh gioi = 1.0, moi tang = 1/9."""
    return (R - 1) + (t - 1) / 9.0


def elem_mult(att, dfn):
    if KHAC.get(att) == dfn:
        return ELEM_ADV
    if KHAC.get(dfn) == att:
        return ELEM_DIS
    return ELEM_NEU


# ----------------------------------------------------------------------------
# SKILL KIT (illustrative) — dung chung cho combatant mo phong
# coef, mp_cost (% max MP), cooldown (luot), type
# ----------------------------------------------------------------------------
SKILLS = {
    "basic":  dict(coef=1.2, mp=-0.08, cd=0, kind="atk"),   # mp am = HOI mp
    "nuke":   dict(coef=3.0, mp=0.35,  cd=2, kind="atk"),
    "aoe":    dict(coef=1.9, mp=0.45,  cd=3, kind="atk"),   # 1v1 chi danh 1 muc tieu
    "shield": dict(coef=0.0, mp=0.30,  cd=4, kind="shield", shield=0.20),
    "ult":    dict(coef=5.2, mp=0.70,  cd=5, kind="atk"),
}


class Fighter:
    def __init__(self, R, t, element, atk_bonus=0.0, hp_bonus=0.0, def_bonus=0.0,
                 tau=1.0):
        p = PL(R, t)
        g = GAMMA ** p
        self.maxhp = HP0 * g * (1 + hp_bonus) * tau
        self.atk = ATK0 * g * (1 + atk_bonus) * tau
        self.defe = DEF0 * g * (1 + def_bonus)
        self.def_ref = DEF0 * g           # moc DR cua rieng canh gioi nay
        self.spd = SPD0 * (GAMMA_SPD ** p)
        self.acc = ACC0 * (GAMMA_ACC ** p)
        self.dodge = DODGE0 * (GAMMA_ACC ** p)
        self.maxmp = MP0 * g
        self.mp = self.maxmp * 0.5
        self.hp = self.maxhp
        self.shield = 0.0
        self.element = element
        self.cd = {k: 0 for k in SKILLS}

    def alive(self):
        return self.hp > 0

    def tick(self):
        for k in self.cd:
            if self.cd[k] > 0:
                self.cd[k] -= 1
        self.mp = min(self.maxmp, self.mp + 0.12 * self.maxmp)   # regen 12%/luot

    def can(self, name):
        s = SKILLS[name]
        return self.cd[name] == 0 and self.mp >= s["mp"] * self.maxmp

    def choose(self):
        # Uu tien: ult > nuke > aoe > basic ; shield khi HP thap
        if self.hp < 0.35 * self.maxhp and self.can("shield"):
            return "shield"
        for name in ("ult", "nuke", "aoe", "basic"):
            if self.can(name):
                return name
        return "basic"


def hit_chance(att, dfn):
    diff = (att.acc - dfn.dodge) / (att.acc + dfn.dodge)
    return min(HIT_CEIL, max(HIT_FLOOR, 0.90 + 0.5 * diff))


def do_attack(att, dfn, coef):
    if random.random() > hit_chance(att, dfn):
        return 0.0  # miss
    raw = att.atk * coef
    dr = dfn.defe / (dfn.defe + C_K * att.def_ref)
    dmg = raw * (1 - dr)
    dmg *= elem_mult(att.element, dfn.element)
    if random.random() < CRIT_BASE:
        dmg *= CRITDMG
    dmg *= random.uniform(VAR_LO, VAR_HI)
    # shield hap thu truoc
    if dfn.shield > 0:
        absorbed = min(dfn.shield, dmg)
        dfn.shield -= absorbed
        dmg -= absorbed
    dfn.hp -= dmg
    return dmg


def act(att, dfn):
    name = att.choose()
    s = SKILLS[name]
    att.mp = max(0.0, min(att.maxmp, att.mp - s["mp"] * att.maxmp))
    att.cd[name] = s["cd"]
    if s["kind"] == "shield":
        att.shield = max(att.shield, s["shield"] * att.maxhp)
    else:
        do_attack(att, dfn, s["coef"])


def simulate(a, b, max_rounds=60):
    for rnd in range(1, max_rounds + 1):
        a.tick(); b.tick()
        # SPD cao di truoc; hoa SPD -> random tie-break (initiative = coin flip)
        order = sorted([a, b], key=lambda x: (x.spd, random.random()), reverse=True)
        for att in order:
            dfn = b if att is a else a
            if att.alive() and dfn.alive():
                act(att, dfn)
        if not a.alive() or not b.alive():
            return (a if a.alive() else b), rnd
    # het gio: ben nhieu %HP hon thang
    return (a if a.hp / a.maxhp >= b.hp / b.maxhp else b), max_rounds


def run(label, mkA, mkB, N=3000):
    wins_a, ttks = 0, []
    for _ in range(N):
        a, b = mkA(), mkB()
        a._tag, b._tag = "A", "B"
        w, rnd = simulate(a, b)
        if w._tag == "A":
            wins_a += 1
        ttks.append(rnd)
    wr = 100 * wins_a / N
    print(f"{label:52s} | winA {wr:5.1f}% | TTK {statistics.mean(ttks):4.1f} "
          f"+/-{statistics.pstdev(ttks):3.1f} rounds")
    return wr, statistics.mean(ttks)


def rand_elem():
    return random.choice(NGU_HANH)


if __name__ == "__main__":
    random.seed(7)

    print("=" * 92)
    print("SCENARIO 1 — MATCHED DUEL (cung canh gioi, tang 1): kiem tra 'nhip' combat moi moc")
    print("  Ky vong: winA ~50% (doi xung), TTK nam trong band 6-16 round o MOI moc.")
    print("-" * 92)
    for R in (1, 8, 16, 24):
        run(f"  R{R} t1  vs  R{R} t1",
            lambda R=R: Fighter(R, 1, "Kim"),
            lambda R=R: Fighter(R, 1, "Thuy"))  # Kim/Thuy = trung tinh (khong khac)

    print("=" * 92)
    print("SCENARIO 1b — KNOB DO KHO tau (nhan ngan sach stat dich, CUNG canh gioi R8).")
    print("  tau la cong cu designer chinh do kho ENCOUNTER doc lap voi canh gioi.")
    print("  Tim tau cho band win-rate NGUOI CHOI 60-75% (thi luyen 'kho ma lam duoc').")
    print("  (A = nguoi choi tau=1.0 ; B = dich tau thay doi)")
    print("-" * 92)
    for tau in (0.80, 0.90, 1.00, 1.10, 1.20, 1.30):
        run(f"  player R8 (tau1.0) vs dich R8 (tau{tau:.2f})",
            lambda: Fighter(8, 1, "Kim"),
            lambda tau=tau: Fighter(8, 1, "Thuy", tau=tau))

    print("=" * 92)
    print("SCENARIO 2 — CHENH SUC MANH (A = ben manh hon). Do win-rate cua A.")
    print("  Muc tieu de xuat: +1 tang ~52-56% | +nua dcg (4-5 tang) 60-75%")
    print("                    +1 dai canh gioi ~85-93% | +2 dcg ~98-100% (ap che)")
    print("-" * 92)
    base_R = 8

    def upset(label, mkA, mkB):
        wr, _ = run(label, mkA, mkB)
        print(f"        -> UPSET (ben yeu thang) = {100 - wr:5.1f}%")

    for dt, lbl in [(1, "+1 tang nho"), (4, "+4 tang (~0.44 dcg)"),
                    (5, "+5 tang (~0.56 dcg)")]:
        upset(f"  R{base_R} t{1+dt}  vs  R{base_R} t1   [{lbl}]",
              lambda dt=dt: Fighter(base_R, 1 + dt, "Kim"),
              lambda: Fighter(base_R, 1, "Thuy"))
    upset(f"  R{base_R+1} t1  vs  R{base_R} t1   [+1 dai canh gioi]",
          lambda: Fighter(base_R + 1, 1, "Kim"),
          lambda: Fighter(base_R, 1, "Thuy"))
    upset(f"  R{base_R+2} t1  vs  R{base_R} t1   [+2 dai canh gioi]",
          lambda: Fighter(base_R + 2, 1, "Kim"),
          lambda: Fighter(base_R, 1, "Thuy"))

    print("=" * 92)
    print("SCENARIO 3 — NGU HANH: A khac he B (+10% / -10%), cung canh gioi R8 t1")
    print("  Muc tieu: khac he la loi the chien thuat RO nhung KHONG ap dao tuyet doi")
    print("-" * 92)
    run("  R8 Kim (khac) vs R8 Moc (bi khac)",
        lambda: Fighter(8, 1, "Kim"),
        lambda: Fighter(8, 1, "Moc"))

    print("=" * 92)
    print("SCENARIO 4 — CO DUYEN (CB-7). ActualBonus -> ATK x1.0, HP/DEF x0.3.")
    print("  So sanh nguoi dot pha tang 9 (bonus 0%) vs nguoi nen Cuc Canh.")
    print("  Range cuc canh (e=27): [48%, 120%].  Range sau (e=15): [30%, 75%].")
    print("-" * 92)

    def mk_coduyen(R, bonus):
        return Fighter(R, 1, "Kim",
                       atk_bonus=bonus, hp_bonus=0.3 * bonus, def_bonus=0.3 * bonus)

    # Cung canh gioi R8, so cac muc Co Duyen vs nguoi tang-9 binh thuong
    for b, lbl in [(0.48, "cuc canh NGHICH DUYEN (min 48%)"),
                   (0.84, "cuc canh trung binh (~84%)"),
                   (1.20, "cuc canh KY NGO (max 120%)")]:
        run(f"  R8 [{lbl}]  vs  R8 tang-9 (0%)",
            lambda b=b: mk_coduyen(8, b),
            lambda: Fighter(8, 1, "Thuy"))
    # Lucky vs unlucky cung len cuc canh (variance giua 2 nguoi choi)
    run("  R8 cuc canh KY NGO(120%) vs R8 cuc canh NGHICH(48%)",
        lambda: mk_coduyen(8, 1.20),
        lambda: mk_coduyen(8, 0.48))
    # Kiem tra KHONG dao nguoc ladder qua manh: cuc canh R5 vs tang-9 R6 (+1 dcg thuong)
    print("-" * 92)
    print("  KIEM TRA LADDER-INVERSION: cuc canh R5(120%) co lat nguoc R6 tang-9 thuong?")
    run("  R5 cuc canh KY NGO(120%) vs R6 tang-9 (0%)",
        lambda: mk_coduyen(5, 1.20),
        lambda: Fighter(6, 1, "Thuy"))
    run("  R5 cuc canh NGHICH(48%)  vs R6 tang-9 (0%)",
        lambda: mk_coduyen(5, 0.48),
        lambda: Fighter(6, 1, "Thuy"))
