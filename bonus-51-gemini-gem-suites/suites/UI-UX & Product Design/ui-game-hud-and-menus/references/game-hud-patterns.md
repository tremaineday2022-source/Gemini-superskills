# Game HUD & Inventory UX Patterns Reference

## 1. Standard Screen-Corner HUD Allocation
- **Top-Left**: Player vitals (HP, Stamina/Mana, active status icons).
- **Top-Right**: Minimap / Compass / Active Objective (auto-collapsible).
- **Bottom-Left**: Quick-slot consumables / Weapon wheel / Stance indicator.
- **Bottom-Right**: Ammo / Skill cooldowns / Contextual interaction prompt.
- **Top-Center / Bottom-Center**: Boss health bar & telegraph banners (only during encounters).

## 2. Inventory & Skill-Tree Sanity Rules
- Always provide **Sort**, **Filter by Category**, and **Direct Equipped-vs-Candidate Stat Delta** (`+12 ATK` green / `-4 DEF` red) side by side.
- Support quick-compare and 1-button "Mark as Junk / Favorite Lock" so players never accidentally dismantle hero gear.
