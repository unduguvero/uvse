# Android artifacts and Samsung A16

Mobile source `f5bfbf1e7d432a540e1b3c63dab09d24f78a5c67`, tree `d18a91d18ed9caa79247c358864307e92cab5a8a`, reproduced the 28 December develop tree. The requested APKs use embedded release JavaScript and staging signage, target [the isolated HTTPS staging API](https://api.staging.unduguvero.com/), and use the existing presentation QA signing identity.

| App | Launcher | Package | Version | Deep-link scheme |
| --- | --- | --- | --- | --- |
| Client | Undugu | `com.nanelabs.undugu.member` | 0.1.1 (11) | `undugu-client` |
| Admin | Undugu Admin | `com.nanelabs.undugu.admin` | 0.1.1 (12) | `undugu-admin` |

Config and generated native source confirmed the names and identifiers. Both saved release APKs have embedded bundle digests matching their exact Gradle output, an exact arm64-v8a ABI, minimum SDK 24, target SDK 36 and verified v2 signatures. The certificate SHA-256 `fac61745dc0903786fb9ede62a962b399f7348f0bb6f899b8332667591033b9c` matches the earlier staging QA signer. The files remain in the private evidence folder.

| APK | SHA-256 |
| --- | --- |
| `Undugu-Client-f5bfbf1-arm64-staging.apk` | `c895ba1c4179773e2f418a24a6d9fd861988c0c9ba2b44f83f0ac97ee91bef2a` |
| `Undugu-Admin-f5bfbf1-arm64-staging.apk` | `07ff15b75416f30b151c984faa0134dfce624455446b4e580421477240e20391` |

Both ARM64 APKs installed on the disposable x86_64 API 35 emulator through Android ABI translation. Both terminated at startup when SoLoader selected the x86_64 library path. The verified APKs contain the arm64-v8a React Native library. Treat this as an emulator execution failure and retain physical ARM64 acceptance as blocked. The ABI-matched emulator build uses separate APKs and digests. Review declared camera, microphone, overlay, notification, storage and biometric permissions before production signing.

**Samsung SM-A165F is BLOCKED.** At baseline and during the Android build, `adb devices -l` and ADB mDNS showed no usable device. Earlier physical testing belongs to prior Mobile SHAs. Private x86_64 staging builds observed from 29 December belong to `d3b6250087dc33991461d73c6527745d2b081137`. Those APKs are not the candidate pair. The December 28 GitHub Android workflow job skipped both artifacts.

After authorized ADB connection, verify device model, ABI, Android level, existing package versions and signer compatibility. Use `adb -s "$ANDROID_SERIAL" install -r <verified-apk>` and check the installed artifact digest and activity launch. Run the [feature matrix](05-FEATURE-ROLE-AND-FINANCE-MATRIX.md) with synthetic roles and capture private redacted evidence. Preserve installed app data.
