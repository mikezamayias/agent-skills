# Rule: Unused or Unnecessary Entitlements

- **Guideline**: 2.4.5(i) – Performance
- **Severity**: REJECTION (info request, blocks review)
- **Category**: entitlements

## What to Check

Apps should only declare entitlements that are **actively used** by the app. Apple will request justification for any entitlement that doesn't have matching functionality in the app. If you can't justify an entitlement, it must be removed.

### Commonly Flagged Entitlements (macOS)

- `com.apple.security.network.server` — App acts as a network server
- `com.apple.security.network.client` — App makes outbound network requests
- `com.apple.security.files.downloads.read-only` — App reads the Downloads folder
- `com.apple.security.files.downloads.read-write` — App writes to Downloads
- `com.apple.security.files.user-selected.read-only` — App reads user-selected files
- `com.apple.security.files.user-selected.read-write` — App writes to user-selected files
- `com.apple.security.files.bookmarks.app-scope` — App uses security-scoped bookmarks
- `com.apple.security.temporary-exception.*` — Temporary exceptions (will draw scrutiny)

### iOS Capabilities That Add Entitlements

- Push Notifications → `aps-environment`
- HealthKit → `com.apple.developer.healthkit`
- Sign in with Apple → `com.apple.developer.applesignin`
- iCloud → `com.apple.developer.icloud-*`

### iOS entitlements Apple approves before App Store distribution

- Family Controls (Screen Time APIs: Family Controls, Managed Settings, Device Activity) → `com.apple.developer.family-controls`.
  Apple says that before submitting the app to the App Store you must request permission to use the entitlement (key page, read 2026-11-19).
- Critical Alerts → `com.apple.developer.usernotifications.critical-alerts`.
  The entitlement lets an app send notifications that play a sound "even when the app is locked, muted, or a person uses Do Not Disturb focus", and Apple points to a request form for it.
- Tap to Pay on iPhone (ProximityReader).
  Apple says to coordinate with "a participating payment service provider that is Level 3 certified" and then to "contact Apple and request the entitlement you need".
- Check for the approval before the first App Store archive.
  Grep the code for `import FamilyControls`, `import ManagedSettings`, `import DeviceActivity` and `import ProximityReader`, then confirm the approval is recorded in the verification notes.
  A missing approval may surface at distribution time and not in a debug build (inference, Apple's pages do not say when it fails).

## How to Detect

### Find entitlements files

```bash
# Find all entitlements files
find . -name "*.entitlements" -not -path "./.build/*"
```

### Parse entitlements

```bash
# List all declared entitlements
plutil -p *.entitlements
# or
cat *.entitlements
```

### Cross-reference with code usage

For each entitlement, verify the app actually uses the capability:

```bash
# Network server — is the app running a local server?
grep -rn "NWListener\|GCDWebServer\|Swifter\|Vapor\|HttpServer\|startServer" --include="*.swift" .

# Downloads folder access — does the app read/write Downloads?
grep -rn "Downloads\|downloadsDirectory\|FileManager.*downloads" --include="*.swift" .

# HealthKit — is HealthKit actually used?
grep -rn "HKHealthStore\|HealthKit\|health_kit" --include="*.swift" --include="*.dart" .
```

### Automated audit

```bash
# List entitlements from the built app
codesign -d --entitlements :- /path/to/YourApp.app
```

## Resolution

1. **Remove unused entitlements**: Open the `.entitlements` file in Xcode and remove keys for capabilities you don't use
2. **Remove unused capabilities**: In Xcode → Target → Signing & Capabilities, remove capabilities you don't need
3. **If the entitlement IS needed**: Reply to Apple in App Store Connect explaining how and where the app uses each flagged entitlement
4. **Rebuild and resubmit**: After removing entitlements, Developer Reject the current submission, rebuild, and upload a new binary

## Example Rejection

> **Guideline 2.4.5(i) - Performance**
>
> Issue Description
>
> In order to continue reviewing the app, we require additional information.
>
> The app uses one or more entitlements which do not appear to have matching functionality within the app. Please reply to this message in App Store Connect and describe how and where the app uses the following entitlements.
>
> ---
>
> • com.apple.security.network.server
> • com.apple.security.files.downloads.read-only
>
> ---
>
> Resources
>
> Learn more about Mac App Store requirements in guideline 2.4.5.
