---
name: apple-appstoreconnect-api
description: "App Store Connect Admin API key, Issuer ID, and APNs .p8 backup locations on this Mac (Team T5WDQ2QJCS)"
metadata:
  node_type: memory
  type: reference
  model: Antigravity, Gemini 4 Neon, xhigh effort
  modified: 2026-11-29T16:44:00Z
---

An App Store Connect **Admin** API key (`Home Soda Machine Mac`, created 2026-11-29) is installed in Apple's default search directory on this Mac:

- Private key: `~/.appstoreconnect/private_keys/AuthKey_9F3Z5BJBXL.p8` (`chmod 600`)
- Metadata JSON: `~/.config/homesodamachine/appstoreconnect.json` (`chmod 600`)
- Key ID: `9F3Z5BJBXL`
- Issuer ID: `69a6de8c-9511-47e3-e053-5b8c7c11a4d1`
- Team ID: `T5WDQ2QJCS`
- `com.derekbreden.SodaMachine` Bundle ID resource: `KZ4VGSU74W`

`xcrun altool` finds `~/.appstoreconnect/private_keys/AuthKey_<KEY_ID>.p8` automatically:

```sh
xcrun altool --list-apps --apiKey 9F3Z5BJBXL --apiIssuer 69a6de8c-9511-47e3-e053-5b8c7c11a4d1
```

`xcodebuild` also accepts `-authenticationKeyPath ~/.appstoreconnect/private_keys/AuthKey_9F3Z5BJBXL.p8 -authenticationKeyID 9F3Z5BJBXL -authenticationKeyIssuerID 69a6de8c-9511-47e3-e053-5b8c7c11a4d1` for headless signing, TestFlight uploads, and provisioning updates, and `https://api.appstoreconnect.apple.com/v1/` accepts ES256 (`ieee-p1363`, `aud: "appstoreconnect-v1"`) JWTs signed with this key.

Topic-Specific APNs keys for `com.derekbreden.SodaMachine` are backed up separately in `~/.config/homesodamachine/apns/` (`AuthKey_9652U7WN73_sandbox.p8`, `AuthKey_B649T3UY6F_prod.p8`). Related: [[render-deploy-status]].
