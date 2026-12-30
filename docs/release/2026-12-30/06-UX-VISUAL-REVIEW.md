# UX and visual verification

The candidate checks verified the generated API contract, NativeKit boundary, Client/Admin UI test suites, app labels, deep-link schemes and Expo web exports. Approval states and restricted actions are subject to verified API capability. Keep physical accessibility and long-form task completion open.

| Area | Current observation | Remaining native evidence |
| --- | --- | --- |
| Branding and entry | Source declares Undugu and Undugu Admin and includes adaptive assets and the presentation label. | Validate complete entry, adaptive icon and splash on launcher and cold start. |
| Themes and narrow layout | The ABI-matched lineage Client and Admin Welcome screens displayed at 360 dp in light and dark on API 35. Four public-entry captures have private SHA-256 receipts. | Rerun on this build in light/dark/system at native handset density, including money columns, wrapping, text scale and logo clipping. |
| Navigation, People and Finance | Generated contract matches the API exactly. ABI-matched lineage builds showed the named synthetic scopes and opened Finance and Settings against the previous hosted staging API. | Verify human-readable workspace names, eligible role switching, navigation and keyboard on real API-backed journeys. |
| Accessibility and recovery | Automated boundaries completed. Physical TalkBack, font scale, touch targets, biometric reentry, safe areas and offline recovery are open. | Capture redacted screenshots and task-level results keyed to installed APK digests. |

No private device screenshots are committed. Record each further capture hash, app, source, installed APK, route, theme, device and scope in the private evidence index.
