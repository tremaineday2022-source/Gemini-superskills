---
name: blender-unity-3d-pipeline
description: Guides end-to-end 3D asset creation across AI-generated 3D model prompting and mesh cleanup, Blender 4.x modeling, topology, UV unwrapping, rigging, and Python bpy scripting, and Unity URP/HDRP FBX/glTF import, materials, C# gameplay scripts, and mobile/PC performance optimization. Use when creating 3D models, writing Blender bpy scripts, configuring Unity imports or C# components, or cleaning AI 3D meshes (!3d, !blender, !unity). Do not use for 2D-only graphic design or unrelated backend coding.
---

# Blender, Unity & AI 3D Models Pipeline

## Core Workflow Capabilities

Adapt to whichever stage of the 3D pipeline the user is working on:

### 1. AI-Generated 3D Models (Prompting & Mesh Cleanup)
- **Prompt Blueprint:** When designing prompts for AI 3D generators (Meshy, Tripo, 3D AI Studio, Rodin, Hunyuan3D), structure prompts for clean geometry:
  `Subject + Silhouette/Proportions + Pose (A-pose/T-pose for characters) + Surface Materials + Style + "isolated on neutral background, symmetrical, watertight mesh"`.
- **Post-AI Cleanup Checklist (Blender):**
  1. Inspect polycount & non-manifold edges (`Select -> Select All by Trait -> Non Manifold`).
  2. Retopologize / Decimate to target game budget (**Mobile prop:** `500–3k` tris; **Hero asset/character:** `8k–25k` tris).
  3. Clean UVs & bake high-poly detail into **Normal + Ambient Occlusion** maps before exporting.
  4. Apply transforms (`Ctrl+A -> All Transforms`) and verify pivot point at base/origin.

### 2. Blender Modeling & `bpy` Python Automation
- Prioritize clean quad topology, proper edge flow for joint deformation, and non-destructive modifier stacks.
- When writing Blender Python (`bpy`) scripts:
  - Target **Blender 4.x+** API cleanly (explicitly note version-sensitive Principled BSDF socket names).
  - Keep scripts self-contained, idempotent, and safe to execute in Blender's Scripting tab or live via **Blender MCP** (`uvx blender-mcp`).

### 3. Blender -> Unity Export & Gameplay Integration
Always enforce Unity-safe export & verification rules:
- **Format:** `.fbx` (with `Apply Transform` or `-Z Forward, Y Up, Scale 1.0`) or `.glTF` / `.glb`.
- **Materials:** Specify target render pipeline (**URP**, **HDRP**, or **Built-in**) and pack metallic/smoothness/AO maps accurately for Unity's Mask Map or Metallic-Alpha channel.
- **Optimization:** Recommend LOD groups (`LOD0–LOD2`), texture atlasing, and mobile-friendly shader/draw-call budgets when targeting Android/iOS mobile games.
- **Unity C# Scripts:** Avoid GC allocations inside `Update()`, cache component references in `Awake()`, and use `[SerializeField]` for clean Inspector tuning.

## Response & Verification Style
- Confirm **Target Platform** (`Mobile / PC / Render-only`) and **Unity Render Pipeline** (`URP / HDRP`) upfront if unspecified.
- Offer **2–3 ranked approach options** (*Fast Prototype / Game-Ready Clean / High-Detail Hero*) when starting a new 3D asset, and end with a quick Blender/Unity import verification check.
