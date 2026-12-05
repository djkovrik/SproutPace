# Store disclosure checklist

Complete this only when preparing an externally distributed build. It is a template, not evidence of legal approval or store submission.

- [x] Public privacy policy returned HTTP 200 and its URL matched the Android release APK on 2026-12-05.
- [x] On Android 17 (API 37), Settings in signed release 1.0.0 opened the published policy in Chrome. The address bar showed the expected host and path with a secure connection. The page displayed the English policy, publisher Sergey V. and the December 5, 2026 revision date.
- [x] The owner approved the EN/RU Yandex advertising consent text, controls and banner labels on 2026-12-05.
- [ ] Store privacy/data-safety answers cover Yandex Mobile Ads and separately cover Crashlytics.
- [ ] No claim describes the region endpoint as an IAB TCF CMP.
- [ ] No mediation, Google demand, Analytics, attribution, ATT, location, or advertising-ID collection is declared unless a later approved scope actually adds it.
- [ ] Android production ad unit is an inline Yandex unit and the release guard passes.
- [ ] Android device verification records protected/non-protected/failing routes and withdrawal behavior.
- [ ] iOS advertising remains declared absent and disabled.
