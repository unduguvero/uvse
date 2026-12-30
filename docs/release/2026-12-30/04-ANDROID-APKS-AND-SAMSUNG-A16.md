# Android artifacts and Samsung A16

Mobile source `14a792f99fa2ee2b1b874ebc20b29ea67db2c856`, tree `8f5b7eaaf22fbb4b223e75f1d1284c14ceeb5974`, carries the December 28 development tree and the scoped dependency fixes and the shared Welcome text contrast correction. The candidate APKs use embedded release JavaScript and staging signage, target [the isolated HTTPS staging API](https://api.staging.unduguvero.com/), and use the existing presentation QA signing identity.

| App | Launcher | Package | Version | Deep-link scheme |
| --- | --- | --- | --- | --- |
| Client | Undugu | `com.nanelabs.undugu.member` | 0.1.1 (11) | `undugu-client` |
| Admin | Undugu Admin | `com.nanelabs.undugu.admin` | 0.1.1 (12) | `undugu-admin` |

Config and generated native source confirmed the names and identifiers. Both saved release APKs have embedded bundle digests matching their exact Gradle output, an exact arm64-v8a ABI, minimum SDK 24, target SDK 36 and verified v2 signatures. The certificate SHA-256 `fac61745dc0903786fb9ede62a962b399f7348f0bb6f899b8332667591033b9c` matches the earlier staging QA signer. The files remain in the private evidence folder.

| APK | SHA-256 |
| --- | --- |
| `Undugu-client-14a792f-arm64-staging.apk` | `3d3bf1e2776998ad3c5371344cc01792304cc0c796741e9280da080b27aaf892` |
| `Undugu-admin-14a792f-arm64-staging.apk` | `9e86991cfc350796d823b3244202405ec7f0a3992a8bb299c1f169c602ce9bfa` |

The earlier lineage ARM64 files installed through Android translation on the disposable API 35 x86_64 emulator and stopped at startup when SoLoader selected an x86_64 library path. Both current arm64-v8a APKs contain the expected ARM React Native library and embedded bundle. The ABI-matched lineage pair then passed synthetic password/MFA, scoped workspace selection, Finance and Settings reads and sign-out against the December 23 hosted staging deployment. The manifest retains separate identities for lineage and patched artifacts.

Both current x86_64 APKs matched the installed bytes by SHA-256. Both completed password/MFA, scope selection, Finance and Settings, background lock, reauthentication and sign-out against the exact HCode deployment. The prior dependency-patched build verified that the Client and Admin schemes resolve to their own Android packages and that guarded Finance redirects signed-out users to authentication. Each scope has its own artifact receipt.

**Samsung SM-A165F is BLOCKED.** ADB did not expose an authorized physical Samsung target. Prior Samsung results belong to earlier source and artifact digests. Both hosted Android jobs skipped. The signed artifacts above were built and verified locally with the existing staging QA identity. Review the declared camera, microphone, overlay, notification, storage and biometric permissions before production signing.

After authorized ADB connection, verify device model, ABI, Android level, existing package versions and signer compatibility. Use `adb -s "$ANDROID_SERIAL" install -r <verified-apk>` and check the installed artifact digest and activity launch. Run the [feature matrix](05-FEATURE-ROLE-AND-FINANCE-MATRIX.md) with synthetic roles and capture private redacted evidence. Preserve installed app data.
