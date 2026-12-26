# Mobile & Desktop App Architecture & Release Guide

## 1. Modern State Management Picks (2026 Defaults)

| Stack | Recommended Default | Local Persistent DB |
| :--- | :--- | :--- |
| **Flutter** | Riverpod or Bloc/Cubit | Drift (SQLite) + `flutter_secure_storage` |
| **React Native / Expo** | TanStack Query + Zustand | Expo SQLite / WatermelonDB + `expo-secure-store` |
| **iOS (SwiftUI)** | `@Observable` (Observation framework) | SwiftData / GRDB + Keychain |
| **Android (Compose)** | `ViewModel` + `StateFlow` (UDF) | Room + EncryptedSharedPreferences/Keystore |
| **Tauri Desktop** | Frontend state + typed Rust `invoke` commands | SQLite (`tauri-plugin-sql`) + OS Keyring |

## 2. Offline-First Mutation Sync Pattern

1. User triggers action → assign deterministic client `uuid` → immediately write to local SQLite + update UI optimistically.
2. Enqueue `{ id, op, payload, created_at, retries: 0 }` in local `outbox` table.
3. Background sync worker flushes `outbox` in order using `Idempotency-Key: <uuid>` headers; exponential backoff on network errors; surface clear conflict resolution UI only on `409 Conflict`.

## 3. Pre-Release Store & Desktop Checklist

- [ ] **Versioning**: Bump semantic version (`1.2.0`) AND monotonically increasing build number (`versionCode` / `CFBundleVersion`).
- [ ] **Signing & Secrets**: Android Release Keystore + Play App Signing; Apple Distribution cert + Provisioning Profile (managed via Fastlane Match or EAS); macOS notarization + Windows Authenticode for desktop.
- [ ] **Privacy & Permissions**: Accurate App Store Privacy Nutrition Labels / Play Data Safety disclosures; request runtime permissions *in context* right when needed (never a wall of 5 popups on launch).
- [ ] **Crash & Release Health**: Upload debug symbols (dSYMs / ProGuard-R8 mapping files) to Sentry/Crashlytics so production stack traces are readable.
