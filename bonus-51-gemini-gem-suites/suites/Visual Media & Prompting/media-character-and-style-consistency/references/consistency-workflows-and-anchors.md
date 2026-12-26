# Multi-Shot Consistency & Identity Anchor Reference

## 1. Reusable Character Identity Block Template
```text
[IDENTITY LOCK — DO NOT ALTER]:
- Character: [Name], [age range], [distinctive facial geometry & eye color], [exact hairstyle + bangs/locks], [1 unmistakable mark: scar / earring / collar].
- Outfit: [Primary silhouette garment + exact colors], [secondary trim/belt/strap], [footwear/gloves].
- Style Lock: [Exact fixed medium & lighting rendering descriptor].
[SCENE VARIABLE — CHANGE ONLY THIS]:
- Shot/Pose/Emotion: [e.g., Over-the-shoulder medium shot, rain-soaked alley at dusk, gripping brass lantern, tense narrow-eyed glance].
```

## 2. 3D Greybox → AI Concept Paintover Workflow
1. Pose simple 3D primitives or curves in Blender/Three.js to lock exact perspective & scale.
2. Export clean clay render + depth map.
3. Use image reference / Depth ControlNet to paint final anime, painterly, or photorealistic textures over 100% accurate 3D geometry!
