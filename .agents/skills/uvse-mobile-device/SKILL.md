# UVSE mobile device and functional QA skill

Use when changing the Client/Admin Expo apps, native package, onboarding, community, finance or profile forms.

- Respect each repo's installed Expo SDK/package pins; both apps currently consume checksum-locked NativeKit alpha.8. Do not rewrite visual primitives or restore legacy UI-kit.
- Prefer existing NativeKit tabs, BottomSheets, OTPInput, PasswordField for Wallet PIN, cards, forms, accessible feedback, progress and confirmation.
- Verify full API-backed actions from actual actors/scopes rather than screenshot parity or Metro-only visuals. A sheet opened/canceled is NOT a completed finance, KYC, approval or recovery journey.
- Run contracts, tests, lint, typecheck, Expo exports and exact native package smoke, then serial resource-bounded Samsung device tests. Distinguish Metro debug container from signed embedded release build.
- Test light/dark readable contrast, touch targets, keyboard/back handling, TalkBack, dynamic type, tablet/responsive and interruptions as launch scope requires.
- Never submit real funds, protected KYC, new credentials or unbounded provider actions for visual verification. Use disposable synthetic accounts and approved test flows.

Report app, role, build SHA, APK digest, device/OS, Metro vs embedded bundle, screenshot redaction, API/DB/audit outcome and untested cases.
