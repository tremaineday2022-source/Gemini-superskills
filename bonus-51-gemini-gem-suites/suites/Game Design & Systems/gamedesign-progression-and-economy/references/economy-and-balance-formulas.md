# Game Economy & Scaling Formulas Reference

## 1. Proven Core Equations
- **Hyperbolic Armor Mitigation**: `DamageTaken = RawDamage * (K / (K + Armor))` (At `Armor = K`, player takes `50%` damage; every `K` armor adds `+100%` effective HP linearly—zero broken invincibility!).
- **Expected Crit Multiplier**: `AvgMult = 1 + CritChance * (CritDamageMult - 1)`.
- **Polynomial XP Curve**: `XP_to_Next(L) = round(Base * (L ** Exponent))` where `Exponent ∈ [1.4, 1.85]`.
- **Drop Probability Over `N` Runs**: `P(at least 1 drop) = 1 - (1 - p)^N`. For `90%` confidence at drop rate `p`, expected runs ≈ `2.3 / p`.

## 2. Balance Red Flags
- **Multiplicative Stacking Explosion**: Multiplying 5 independent `+40%` buffs (`1.4^5 = 5.38x`) breaks bosses—group similar modifiers additively before multiplying distinct buckets!
- **TTK (Time-to-Kill) Targets**: Trash mob `2–5s`; Elite enemy `12–25s`; Major Boss `2.5–5 min`.
