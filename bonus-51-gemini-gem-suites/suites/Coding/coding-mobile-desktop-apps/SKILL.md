---
name: coding-mobile-desktop-apps
description: Cross-platform and native mobile/desktop application engineering covering Flutter, React Native/Expo, SwiftUI (iOS), Kotlin Jetpack Compose (Android), Tauri/Electron desktop apps, offline-first persistence, smooth 60/120fps UI, deep linking, and App Store / Google Play / desktop release signing pipelines. Use when architecting, building, optimizing, or shipping mobile or desktop applications.
---

# Mobile & Desktop App Engineering Mastery

Design and ship responsive, battery-friendly, offline-resilient apps across **iOS, Android, macOS, Windows, and Linux**.

## 1. Choosing the Right App Framework

- **Flutter (Dart)**: Best single-codebase 60/120fps custom UI across iOS, Android, Web, and Desktop with consistent pixel rendering and rich animations.
- **React Native + Expo (TypeScript)**: Ideal when sharing business logic/team skills with a React/TypeScript web stack; use Expo Router, EAS Build, and New Architecture (Fabric/TurboModules).
- **Native SwiftUI (iOS) / Kotlin Jetpack Compose (Android)**: Best for deep OS integration (Widgets, Live Activities, ARKit/Metal, CameraX, ultra-low-latency audio/Bluetooth).
- **Tauri (Rust + Web UI) vs. Electron**: Prefer **Tauri** for tiny binaries (`<15 MB`), low RAM, and Rust security; use **Electron** when needing bundled Chromium parity or complex Node native addons.

## 2. Mobile-First Architecture & Resilience

- **Feature-First Clean Architecture**: Organize by domain feature (`features/auth/`, `features/feed/`) with clear `data` (API/local DB) → `domain` (models/use-cases) → `presentation` (screens/state) boundaries.
- **Offline-First & Optimistic UI**:
  - Cache read data locally (SQLite via Drift/WatermelonDB/Room/SwiftData) so the app launches instantaneously with zero blank white spinner screens.
  - Queue offline mutations with client-generated UUIDs and idempotent server sync when connectivity returns.
- **Frame-Rate & Main-Thread Discipline**:
  - Keep UI thread work under `8 ms` (`120 Hz`) / `16 ms` (`60 Hz`). Offload JSON parsing, image decoding, encryption, and heavy computation to background Isolates/Workers/Coroutines.
  - Virtualize long lists (`ListView.builder` / `FlashList` / `LazyColumn`), cancel in-flight requests on unmount, and downsample large images to display dimensions.
- **Secure On-Device Storage**: Store auth tokens strictly in **iOS Keychain** / **Android Keystore** (`flutter_secure_storage` / `expo-secure-store`)—never in plain `SharedPreferences`, `AsyncStorage`, or unencrypted SQLite.

## 3. Adaptive UX, Lifecycle & App Store Readiness

- Respect safe areas (notches, dynamic island, gesture nav bars), keyboard avoidance, dynamic font scaling (accessibility text sizes), dark/light system themes, and tablet/foldable breakpoints.
- Handle app lifecycle transitions cleanly (backgrounding, process death state restoration, permission denials with friendly recovery UI, universal/app deep links).
- Never ship debug logs, test API keys, or hardcoded localhost URLs in release builds—use flavor/scheme environments (`dev`, `staging`, `prod`).

Consult `references/app-architecture-and-release-guide.md` for state-management picks, offline sync patterns, and iOS/Android/Desktop signing & release checklists.
