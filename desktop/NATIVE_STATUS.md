# Mito native desktop — Tauri 2 migration

This directory contains the native Tauri host. The Vue/Vite static web build **does not** prove that a desktop executable or installer is usable.

## Current implementation

- Rust main.rs delegates to the existing lib.rs command handlers. The invalid C source formerly stored in main.rs has been replaced; its history remains accessible in Git.
- Cargo.toml uses Tauri 2 and Tauri Build 2. The canonical application configuration is src-tauri/tauri.conf.json, using the v2 schema.
- capabilities/main.json grants only core:default to the main window. There are deliberately **no** broad filesystem, shell, HTTP or window plugin permissions copied from the prior Tauri 1 allowlist.
- Native release bundling is deliberately disabled (bundle.active=false). The repository does not supply platform icons, signing material, or a committed src-tauri/Cargo.lock required for reproducible distribution.

## Validation and development

The native-tauri-check CI job installs Linux WebKit dependencies, builds the Vue frontend and runs cargo check --manifest-path desktop/src-tauri/Cargo.toml --all-targets. tests/test_desktop_native_contract.py also checks static contracts without needing a Rust toolchain.

**Current limitations:** A successful cargo check proves type checking, not that the window renders or the CLI integrations work. Both run_mito_command and execute_command now return explicit errors rather than launching an unverified relative executable or falsely reporting success for placeholder model operations. The actual native CLI binary and model execution are not implemented by this PR. Native runtime integration tests, policy review of process execution, app icons, Cargo.lock generation, cross-platform installers and signing remain open and must be verified before enabling distribution.

## References

- https://v2.tauri.app/start/migrate/from-tauri-1/
- https://v2.tauri.app/start/project-structure/
- https://v2.tauri.app/security/capabilities/
