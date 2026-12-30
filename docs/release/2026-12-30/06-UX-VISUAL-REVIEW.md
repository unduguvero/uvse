# UX and visual verification

The candidate checks verified the generated API contract, NativeKit boundary, Client/Admin UI test suites, app labels, deep-link schemes and Expo web exports. Approval states and restricted actions are subject to verified API capability. Keep physical accessibility and long-form task completion open.

| Area | Current observation | Remaining native evidence |
| --- | --- | --- |
| Branding and entry | Source declares Undugu and Undugu Admin and includes adaptive assets and the presentation label. The patched APKs resolved the correct Android packages for their sign-in and protected Finance links. While signed out, both Finance links led to authentication. | Validate complete entry, adaptive icon and splash on launcher and cold start. |
| Themes and narrow layout | The current ABI-matched Client and Admin Welcome screens passed at 360 dp in light and dark on API 35. The light-theme description sample improved from 3.46:1 to 13.39:1 and the current dark sample measured 15.72:1. Four public-entry captures have private SHA-256 receipts. [WCAG text contrast criterion](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) | Rerun on this build in light/dark/system at native handset density, including money columns, wrapping, text scale and logo clipping. |
| Navigation, People and Finance | Generated contract matches the API exactly. The current ABI-matched builds showed the named synthetic scopes and opened Finance and Settings against the exact hosted staging API. | Verify human-readable workspace names, eligible role switching, navigation and keyboard on real API-backed journeys. |
| Accessibility and recovery | Automated boundaries completed. Physical TalkBack, font scale, touch targets, biometric reentry, safe areas and offline recovery are open. | Capture redacted screenshots and task-level results keyed to installed APK digests. |

No private device screenshots are committed. Record each further capture hash, app, source, installed APK, route, theme, device and scope in the private evidence index.
