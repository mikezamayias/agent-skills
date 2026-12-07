# Phase: Store Compliance

## Tier

T1 — Ship Blocker

## Inputs

- Stack profile (subscriptions, analytics, UI framework)
- Overlay checks (project-specific store requirements)
- Scope: full project (not file-scoped — checks project-level config)
- Platform targets: detect from `pubspec.yaml` `platforms:` or presence of `ios/` and `android/` directories

## Guidelines Fetch

Before running checks, fetch the latest store guidelines:

### Apple App Store

- Fetch: <https://developer.apple.com/app-store/review/guidelines/>
- Index the content for searchable reference
- Key sections: 1.x (Safety), 2.x (Performance), 3.x (Business), 4.x (Design), 5.x (Legal)

### Google Play Store

- Fetch: <https://support.google.com/googleplay/android-developer/topic/9858052> (Policy Center)
- Fetch: <https://play.google.com/about/developer-content-policy/>
- Index for searchable reference
- Key areas: Privacy, Payments, Content, Ads, Store Listing

### Fallback

If fetch fails (network, rate limit), fall back to the built-in checklist below. Note in the report: "Guidelines fetched on {date}" or "Using cached checklist — fetch failed".

### Guideline Delta Detection

After fetching, compare against the last fetched version (stored in `references/store-guidelines-cache.md`):

- If new sections detected: flag as "NEW GUIDELINE — review manually"
- Update cache after successful fetch

### App-type rejection checklists

For iOS and macOS targets, also load [../references/app-store-rules/README.md](../references/app-store-rules/README.md) and run the app-type checklists and rule files it selects.
They catch rejections by app type, such as subscription disclosure, AI apps, health data and user-generated content.
The live guidelines fetched above win when the two disagree.

## Checks

### iOS — Apple App Store Review Guidelines

#### 1. Privacy (Section 5.1)

##### 1a. Info.plist Privacy Descriptions

- Every permission key in `ios/Runner/Info.plist` must have a user-facing description
- Required keys to check: `NSCameraUsageDescription`, `NSPhotoLibraryUsageDescription`, `NSLocationWhenInUseUsageDescription`, `NSHealthShareUsageDescription`, `NSMotionUsageDescription`, etc.
- Keys for newer or less common frameworks, from Apple's property list pages (read 2026-11-19):
  - `NSAlarmKitUsageDescription` for AlarmKit, iOS 26 and later.
    Apple says that if the key "is missing or its value is an empty string, your app can't schedule alarms with AlarmKit", so a missing key fails silently.
  - `NFCReaderUsageDescription` for Core NFC.
    Apple says "You're required to provide this key if your app uses APIs that access the NFC hardware".
  - `NSNearbyInteractionUsageDescription` for Nearby Interaction.
    The system shows its value in the first prompt before a session starts.
  - `NSLocalNetworkUsageDescription` for any use of the local network.
    Apple says "Any app that uses the local network, directly or indirectly, should include this description", which includes Bonjour and direct connections to local hosts.
  - `NSSpeechRecognitionUsageDescription` for the Speech framework.
    Apple says that without it "your app crashes when it calls requestAuthorization(\_:)".
- **Critical if**: Permission key exists without description string
- **Critical if**: Description is generic ("This app needs access") instead of explaining specific use
- **Method**: Read Info.plist, check all `NS*UsageDescription` keys and `NFCReaderUsageDescription`
- **Method** addition for native Apple projects: grep the Swift sources for `import AlarmKit`, `import CoreNFC`, `import NearbyInteraction`, `import Speech`, `NWBrowser` and `NWListener`, and confirm each hit has its key in `Info.plist` or `project.yml` `info.properties`.

##### 1b. Privacy Policy

- App must have a privacy policy URL in the App Store Connect metadata field and an easily accessible link within the app (Guideline 5.1.1(i)).
- Info.plist has no privacy policy key.
- Check: repo store metadata (for example `fastlane/metadata/{locale}/privacy_url.txt`) and in-app links.
- **Critical if**: No privacy policy URL configured
- **Method**: Grep store metadata and presentation code for the privacy policy URL

##### 1c. App Tracking Transparency (ATT)

- If app tracks users, it must get permission through the App Tracking Transparency APIs (Guideline 5.1.2(i)).
- Apple defines tracking as linking user or device data from the app with other companies' data for targeted advertising or advertising measurement, or sharing it with data brokers.
- An analytics SDK such as `posthog_flutter` or `firebase_analytics` is not tracking by itself.
- Check: IDFA access, ad or attribution SDKs (`facebook_app_events`, `google_mobile_ads`, `appsflyer_sdk`, `adjust_sdk`, or similar), and data sharing with ad networks or data brokers.
- If tracking: verify `NSUserTrackingUsageDescription` in Info.plist and the ATT prompt in code.
- **Critical if**: Tracking present without ATT implementation
- **Method**: Check pubspec for ad and attribution SDKs and IDFA use, then check Info.plist for the ATT key

#### 2. Login Services (Section 4.8)

- If app uses a third-party or social login (Google, Facebook, X, or similar) for the primary account, it must also offer an equivalent login option that limits data collection to name and email, lets users keep their email private, and does not collect interactions for advertising without consent.
- Sign in with Apple meets these requirements, but Guideline 4.8 does not mandate it specifically.
- Check: Scan auth code for social login providers
- **Critical if**: Social login present without Sign in with Apple or another login option meeting the 4.8 criteria
- **Method**: Grep for Google/Facebook/X sign-in SDKs, then Sign in with Apple or another qualifying option

#### 3. In-App Purchase (Section 3.1)

- If app sells digital content/subscriptions: must use Apple IAP (not Stripe, PayPal, etc. for digital goods)
- Check: If `purchases_flutter` or `in_app_purchase` is present, this is handled
- **Critical if**: App charges for digital content via external payment (Stripe SDK for subscriptions)
- **High if**: App has subscription but no restore purchases button
- **Method**: Check pubspec for payment SDKs, check UI for restore button
- Every paywall, discount or one-time offer variant must ship in a reviewed binary and be described in Notes for Review before it can be enabled remotely, because Guideline 2.3.1(a) requires changes described "with specificity in the Notes for Review section" and rejects generic descriptions.
- **High if**: Remote config or a paywall SDK can switch to an offer screen that no submitted Notes for Review text describes.
- **Method**: Grep paywall and remote config code for offer, discount and countdown screens, then check the review notes for each one.

##### 3a. Restore Purchases

- Apps with subscriptions must provide a "Restore Purchases" button
- **Critical if**: Subscription app with no restore mechanism
- **Method**: Grep for "restore" in subscription-related files

#### 4. Minimum Functionality (Section 4.2)

- App must provide sufficient functionality beyond a simple website wrapper
- **High if**: App appears to be primarily a WebView wrapper (check for `WebView` as primary content)
- **Method**: Check if main content uses WebView

#### 5. Launch Crash (Section 2.1)

- App must not crash on launch
- **Critical if**: `flutter test` or build fails (covered by Testing phase, but cross-reference)
- Note: This is a runtime check — the skill can verify the app builds, but launch testing requires device/simulator
- Apple's Guideline 2.4.1 says iPhone apps should run on iPad whenever possible and to test for crashes and bugs (read 2026-11-05).
  If the app is not iPhone-only by design, run the launch and the sign-in, purchase and account deletion paths once on an iPad simulator, because one developer reports review also opens apps on an iPad (single reply report, not confirmed by Apple).
- **Medium if**: The project targets iPad and no iPad run is recorded in the verification notes
  Targeting iPad means `TARGETED_DEVICE_FAMILY` includes `2` in `ios/Runner.xcodeproj/project.pbxproj` (Xcode's "Targeted Device Families" build setting, where 1 is iPhone and 2 is iPad, read in Xcode's own build setting description 2026-11-07), or, for an Expo app, `ios.supportsTablet` set to `true` (default `false`, Expo app config reference, read 2026-11-07).
  For a Flutter project, read the Xcode setting, because a Flutter-specific tablet setting was not verified.

#### 5a. Release Build Reaches Production Services (Section 2.1)

- Apple's Guideline 2.1 says to "Enable backend services so that they're live and accessible during review" (guidelines page, Last Updated October 16, 2026, read 2026-11-18).
- Check the release configuration for an API base URL containing `localhost`, `127.0.0.1`, `staging` or `ngrok`, and for cleartext `http://` hosts.
  Flutter apps keep release hosts in the `--dart-define` values, flavor files or `.env` that CI uses for the release build.
  Swift apps keep them in `.xcconfig` files or the release scheme's environment and build settings.
  Kotlin apps keep them in `buildTypes` in `build.gradle`.
- **Critical if**: The release configuration points at a local or staging host (inference from Guideline 2.1)
- If the app uses a CloudKit container, Apple's documentation says apps in the App Store access only the production environment and the development schema must be deployed to production before publishing (Apple, "Deploying an iCloud container's schema", read 2026-11-18).
  One third-party checklist reports App Review rejections when the schema was never deployed (single report, not confirmed by Apple).
- **High if**: The app uses CloudKit and the verification notes do not record the schema deploy
- **Method**: Grep the release configuration for the strings above, and read the production schema state in the CloudKit Dashboard, which a scan cannot see, so record it as manual

#### 6. App Icons and Launch Screen

- Must have proper app icon (not default Flutter icon)
- Must have launch screen (not default Flutter splash)
- **High if**: Default Flutter icon detected (`ic_launcher.png` is the Flutter template icon)
- **High if**: Default Flutter launch screen (`launch_background.xml` is unmodified)
- On Android 12 and later the system draws the splash, so check `android/app/src/main/res/values-v31/styles.xml` (or `values/styles.xml`) for `android:windowSplashScreenBackground` and `android:windowSplashScreenAnimatedIcon`, and treat a missing one as a Medium finding, because the system default is the launcher icon on a single-color window background (Android Developers, "Splash screens" and "Migrate your existing splash screen implementation to Android 12", read 2026-11-03).
- **Medium if**: the `NormalTheme` (`io.flutter.embedding.android.NormalTheme` in `AndroidManifest.xml`) has no solid background color close to the first Flutter screen, because Flutter says that background shows briefly after the launch screen, on orientation change and on Activity restoration (docs.flutter.dev Android splash screen page, read 2026-11-03).
- **Medium if**: the starting Android activity shows its own splash Activity on top of the system splash, because Android 12 and later then shows two splashes.
- Cold start from a release build on an Android 12 or later device, watched at first frame, is the only way to confirm there is no flash (the skill cannot run this, so list it as manual).
- **Method**: Check `ios/Runner/Assets.xcassets/AppIcon.appiconset/` and `android/app/src/main/res/`

#### 7. Metadata Completeness

- Bundle ID must not contain "example" or "com.example"
- Display name must be set (not "Runner")
- **Critical if**: Bundle ID contains "example"
- **High if**: Display name is "Runner" or default template name
- **Method**: Read `ios/Runner.xcodeproj/project.pbxproj` or Info.plist for bundle ID and display name

#### 7a. Automated Review SDK False Flags

Apple runs automated binary analysis as the first review stage (observed field behavior since April 2026).
It scans for SDK signatures and rejects on mismatches with declared metadata, even when the flagged capability is unused.

- Attribution and purchase SDKs (`purchases_flutter` / RevenueCat, `adjust_sdk`, `appsflyer_sdk`, similar) are flagged as "app includes advertising". Instant rejection if the Age Rating "Advertising" descriptor is "No" and no clarifying note exists.
- Auth SDKs in the binary (notably Firebase Anonymous Auth via `firebase_auth`) are flagged as "app has a login" and a demo account is demanded, even with no real login flow.
- Field-verified fix: state the facts in App Review Information notes ("This app has no ads and no login functionality") or provide a demo account. Devs report approval minutes after adding the note.
- **High if**: Stack profile has a purchase/attribution SDK but no ads, or `firebase_auth` without a full login flow, and no review-notes text covering it is found in repo metadata (`fastlane/metadata/review_information/`, asc metadata, `store_assets/`)
- Create and test the demo account on the day of submission, and confirm the backend and feature flags it needs are live.
- **Method**: Cross-reference stack profile SDKs against age-rating intent and grep repo metadata for review notes / demo account entries

#### 7a-2. Hidden, dormant or undocumented features (Guideline 2.5.19)

- Guideline 2.5.19, new in the October 2026 update, bars "hidden, dormant, or undocumented features" and says hiding them in the binary, such as through code obfuscation, is grounds for removal of the app and termination of the developer account.
  Apple's news says the target is an app that shows one thing in review and changes after approval.
- Every feature, paywall variant or flagged path that the shipped binary can reach must be visible to a reviewer or described in Notes for Review.
  A flag that is off and documented is not what the rule describes, so the check is to find paths that review cannot reach or that Notes do not describe, and not to delete every flag.
  One course author advises deleting all feature flags, debug menus and dormant paywalls, which goes further than Apple's text (inference, not an Apple rule).
- **High if**: A debug menu, hidden gesture, remote switch or server-enabled screen can reach functionality that no Notes for Review text describes
- **Method**: Grep for debug menus, hidden gestures, remote config reads, `#if DEBUG` code that survives into Release, and obfuscation settings, then compare against the review notes
- Also grep user-facing strings and URLs for "Coming soon", "TODO", "Lorem ipsum" and `example.com`, because Guideline 2.1(a) says placeholder text, empty websites and temporary content should be scrubbed before submission.

#### 7b. Account Deletion (Section 5.1.1(v))

- If the app supports account creation, it must offer account deletion within the app.
- Apple's page "Offering account deletion in your app" (read 2026-11-05) adds that deletion must remove the entire account record with its personal data, and that offering only temporary deactivation is insufficient.
- It applies to guest accounts created automatically and to apps whose account creation happens on the web.
- A link out to a website is allowed only if it goes straight to the page where deletion is completed.
  Apps outside highly regulated industries should not require a phone call, email or chat to delete.
- Apps that support Sign in with Apple should revoke the user's tokens with the Sign in with Apple REST API on deletion, so a server-side delete function must call it.
- For an auto-renewable subscriber, the flow should say that billing continues through Apple and point to `showManageSubscriptions` or <https://apps.apple.com/account/subscriptions/>.
  Deletion may be scheduled for the subscription's expiry only if an immediate delete option also exists.
- **Critical if**: Account creation exists without an in-app deletion path
- **Method**: Grep auth and settings code for sign-up and account deletion flows
- **High if**: The deletion path only deactivates, needs email or chat support, or a Sign in with Apple app has no token revocation call in its delete code

#### 7c. Privacy Manifest and Required Reason APIs

- Uploads must declare approved reasons for required reason APIs used by the app or its SDKs, in a `PrivacyInfo.xcprivacy` privacy manifest.
- Apps with SDKs on Apple's commonly used third-party SDK list need those SDKs' privacy manifests and signatures.
- Plugins and SDKs ship their own manifests, and the app's `ios/Runner/PrivacyInfo.xcprivacy` covers the app's own code.
- **Critical if**: App code uses required reason APIs without a manifest declaring them, or a plugin/SDK that uses them is pinned to a version without its own manifest
- **Method**: Check for the manifest file, then generate Xcode's privacy report for the archive and look for missing reasons

#### 7d. Build Toolchain

- Since April 28, 2026, uploads must be built with Xcode 26 or later using the iOS 26 SDK.
- Since September 9, 2026, iOS and iPadOS uploads must target iOS 13 or later.
- Starting April 2027, Apple's Submitting page says iOS and iPadOS uploads must be built with the iOS and iPadOS 27 SDK or later and target iOS 15 or later, and tvOS, visionOS and watchOS uploads need their 27 SDK (<https://developer.apple.com/app-store/submitting/>, read 2026-11-01).
  Apple's Upcoming requirements page did not list this on the same day, and the Submitting page gives only a month, so treat the day as unknown and check both pages before final judgment.
- A Flutter app sets the iOS target in `ios/Podfile` (`platform :ios`) and in `IPHONEOS_DEPLOYMENT_TARGET`, so raise both to 15.0 before April 2027 (inference, not measured on a Flutter project).
  A plugin can require a higher target than 15.0.
  In one author's CocoaPods build `google_mlkit_commons` needed 15.5 and `pod install` stopped with "requires a higher minimum iOS deployment version than your application is targeting" (single report).
  A later pull request on that plugin relaxed its Swift package manifests to iOS 15 (`flutter-ml/google_ml_kit_flutter` pull request 913, read 2026-11-08), so recheck the figure per plugin version.
  Under Swift Package Manager Xcode reports a "Target Integrity" error that names the package and its required platform version, and the fix is to raise Minimum Deployments in Xcode and run `flutter build ios --config-only` (Flutter docs, "Swift Package Manager for app developers", read 2026-11-08).
  Raise `platform :ios` and the Xcode target to the highest value any plugin requires, and record that value as the app's real minimum.
- `asc validate --app APP_ID --version-id VERSION_ID --ipa ./App.ipa` reports the minimum OS as Info until 2027-04-01 and then as a Warning, and reads the SDK from the IPA, because the App Store Connect API does not expose the SDK version (`asc` 6.3.0 pull request text, read 2026-11-01, not run against an app).
- Fetch the current requirement before final judgment.
- **Critical if**: CI or local build uses an older Xcode, or `IPHONEOS_DEPLOYMENT_TARGET` is below the minimum
- **Method**: Read CI workflow Xcode version and `ios/Podfile` / `project.pbxproj` deployment target

### Android — Google Play Store Policies

#### 8. Privacy Policy

- All Play apps must post a privacy policy link in Play Console and a privacy policy link or text within the app, even apps that access no personal and sensitive user data.
- **Critical if**: No privacy policy URL
- **Method**: Check AndroidManifest.xml for permissions, check for privacy policy configuration

#### 9. Permissions

- AndroidManifest.xml must only request permissions the app actually uses
- **High if**: Permission declared but not used in code (over-requesting)
- Common over-requests: `INTERNET` (always needed), `CAMERA`, `READ_EXTERNAL_STORAGE`, `ACCESS_FINE_LOCATION`
- `READ_EXTERNAL_STORAGE` grants no media access for apps targeting Android 13 (API 33) or higher, which must use granular media permissions instead.
- Play's Photo and Video Permissions policy allows `READ_MEDIA_IMAGES` and `READ_MEDIA_VIDEO` only for apps whose core functionality needs broad photo or video access, and other apps must use the system photo picker.
- **Critical if**: `READ_MEDIA_IMAGES` or `READ_MEDIA_VIDEO` declared without a core broad-access use case
- **Method**: Read AndroidManifest.xml, cross-reference permissions with actual usage in Dart code

#### 10. Target SDK Version

- Google Play requires `targetSdkVersion` to meet the current minimum. Fetch the current requirement before final judgment.
- Since August 31, 2026, new apps and updates must target Android 16 (API 36) or higher, except Wear OS and Android Automotive OS (API 35 or higher) and Android TV and Android XR (API 34 or higher).
- Extensions to November 1, 2026 can be requested in Play Console.
- Apps targeting Android 15 (API 35) or higher must support 16 KB memory page sizes on 64-bit devices, and from February 1, 2027 updates without 16 KB support cannot be released.
- **High if**: Native libraries (plugins or NDK code) are not 16 KB aligned
- **Critical if**: `targetSdkVersion` below Play Store minimum
- **Method**: Read `android/app/build.gradle` or `build.gradle.kts` for `targetSdk` / `targetSdkVersion`, noting Flutter's default `flutter.targetSdkVersion`
- From April 2027, Google Play requires an app that offers sign-in, optional or mandatory, to support zero-tap restore credentials when a user moves to a new Android phone by device-to-device transfer or cloud backup (Google Play's technical quality requirements page, <https://support.google.com/googleplay/android-developer/answer/17492799>, read 2026-11-14, which gives no exact day in April).
  The page says its requirements are not optional, and that not meeting one "can affect an app's visibility and publishing capabilities on Google Play".
  Apps with no sign-in, and signed-out or guest users, are not affected.
  The page says games are currently out of scope, with dedicated guidance expected in 2027.
  It applies to mobile and tablet only, and permanently private apps and enterprise device management apps are outside its scope.
  Apps under strict regulatory or compliance mandates that affect sign-in, such as financial services or healthcare, may request an exemption in Play Console before the enforcement date.
  An app whose Block Store integration was in production and restoring sign-in state on or before September 30, 2026 counts as compliant, and a later Block Store integration does not.
- The restore key is created at app startup and right after sign-in, deleted at sign-out, removed when the app is uninstalled or its data cleared, and checked by a WebAuthn relying party server (Android Developers Restore Credentials implementation page, <https://developer.android.com/identity/sign-in/restore-credentials-implementation>, read 2026-11-14).
  It needs Android 9 or later, Google Play services 24.22 or later and `androidx.credentials` 1.5.0 or later, and the app must catch `CreateCredentialProviderConfigurationException` and `GetCredentialProviderConfigurationException` on devices without Play services.
- **High if**: The app has sign-in and no restore credential creation or retrieval, and no Block Store integration that shipped by September 30, 2026, is found
- **Method**: Grep for `CreateRestoreCredentialRequest`, `GetRestoreCredentialOption`, `TYPE_CLEAR_RESTORE_CREDENTIAL` and Block Store (`blockstore`, case-insensitive), or a plugin that wraps them.
  For a Block Store match, check the release date of the first build that shipped it.
  A bare `ClearCredentialStateRequest` is not evidence, because ordinary sign-out code uses it too.
  A Flutter app uses a plugin or a platform channel, which this check has not tested.
  The severity and the grep method are this skill's inference, not Google's.
- From February 2027, Google Play evaluates two new core vitals metrics, memory usage (anonymous RSS plus swap) and bitmap memory usage, against bad behavior thresholds, using the last 28 days of data and the 90th percentile per app state (Google Play's technical quality requirements page, read 2026-11-14).
  It applies to mobile and tablet only, and Play evaluates every app version with data, which is Android 13 and later for both metrics.
  Thresholds depend on the Play Console category (apps or games) and the device RAM tier.
  For an app on a device with 8 GB of physical RAM, the apps table gives 2.25 GB in the foreground and 1.5 GB for user-perceived services and for background, with no threshold for cached.
  The 0 to 4 GB tier (up to 3200 MB total memory) and the 16 GB and above tier (above 18432 MB total memory) have no memory usage threshold in either table.
  Bitmap memory has no foreground threshold, and the bad behavior line is above 200 MB for user-perceived services and for background, and above 400 MB for cached.
  Read Android vitals, Memory, in Play Console before the date and compare the 90th percentile with the page's row for the common RAM tiers, because Google may change the figures.
- **Medium if**: A heavy image or media screen has no memory measurement on a mid-range Android device

#### 11. Data Safety

- All published Play apps, including those on closed, open, or production testing tracks, must complete the Data safety form, even if they collect no user data.
- **High if**: No Data safety declaration is configured or drafted
- Data safety can be drafted from repo evidence and uploaded through the Android Publisher API `applications.dataSafety` when a Safety Labels CSV is available, but user confirmation is required because the declaration is a legal/policy claim.

#### 11a. Account Deletion

- Apps that enable account creation must provide an in-app path to delete the account and associated data, and a web link resource where users can request deletion.
- **Critical if**: Account creation exists without both the in-app path and the web deletion link
- **Method**: Grep auth and settings code for deletion flows, and check store metadata for the deletion URL

#### 12. Billing Policy

- Digital goods must use Google Play Billing (similar to Apple IAP rule)
- **Critical if**: External payment for digital subscriptions without Play Billing
- **Method**: Same check as iOS IAP — verify `purchases_flutter` or `in_app_purchase`

### Store Assets & Marketing Materials

#### 13. Store Screenshots

Store screenshots must exist in the project repo. Expected location: `store_assets/screenshots/` or `assets/store/screenshots/` or `metadata/screenshots/`.

##### 13a. Screenshot Existence

- **Critical if**: No store screenshots directory found in the repo
- **Critical if**: Screenshot directory exists but is empty
- **Method**: Glob for common screenshot directory patterns

##### 13b. Screenshot Completeness (iOS)

- Required device sizes: Apple's "Required device sizes" section names "iPhone with Dynamic Island (medium display)" (1179 x 2556 or 1206 x 2622 portrait) for iPhone, and "iPad 13-inch display" if the app runs on iPad.
- Apple does not tie either iPhone size to a device.
- If the interface is consistent across sizes, App Store Connect scales the highest required resolution down for smaller displays.
- Minimum: 3 screenshots per device size by catalog policy (App Store Connect requires at least 1 and accepts up to 10)
- **High if**: Fewer than 3 screenshots per required device size
- **Method**: Count image files per device size subdirectory

##### 13c. Screenshot Completeness (Android)

- Required: At least 2 screenshots across device types, max 8 per device type
- Optional: 7-inch tablet, 10-inch tablet
- **High if**: Fewer than 2 phone screenshots
- **Method**: Count image files in Android screenshot directory

##### 13d. Screenshot Format

- iOS: PNG or JPEG, correct resolution per device, no alpha channel or transparency
- Android: JPEG or 24-bit PNG (no alpha), min 320px, max 3840px per side, and the longer side cannot exceed twice the shorter side
- **High if**: Screenshots in wrong format or resolution
- **Method**: Read image dimensions (if possible) or check file extensions

##### 13e. Screenshots Show the App in Use (iOS)

- Guideline 2.3.3: App Review takes the set of screenshots for each supported device into account and approves only submissions where more than half of the screenshots show the app in use.
- Apple's example: with 3 screenshots per device, 2 must show the app in use on that device, and with 4 screenshots, 3 must.
- Screenshots should show the app in use, and not merely the title art, a login page, or a splash screen.
- App Review also assesses each localization separately, so a set in a non-English locale with more promo slides can fail when the English set passes (inference from Apple's FAQ, which states the per-localization assessment and not this case).
- Overlays and text are allowed if the primary app functionality is not obscured and the overlays do not crowd out the app.
- Apple recommends refreshing screenshots with each version and showing other configurations such as Dark Mode.
- An image of the app can span several screenshots (Apple's FAQ), and Apple does not say how each slice counts.
- Apple's page also says: "Don't submit screenshots that misrepresent the app's actual interface or include misleading marketing or promotional materials."
- Apple's page also says: "Screenshots that reference third-party platforms, such as in a status bar, are assessed under App Review Guideline 2.3.10."
- Source: <https://developer.apple.com/help/app-review/guideline-reference/2-3-3-screenshots>, read 2026-11-12 and again 2026-11-14.
- **High if**: Half or fewer of the screenshots for any device and locale combination show the app in use
- **High if**: A screenshot shows an interface the app does not have, or a status bar or overlay that names a third-party platform (inference, because Apple only says such screenshots are assessed under Guideline 2.3.10)
- **Medium if**: A slide counted as in use has its capture mostly covered by a badge, headline or device-less artwork (inference from Apple's wording on obscuring)
- **Method**: Read the screenshot plan or captions in `store_assets/` for every locale folder, view the images if possible, and tally in-use slides against the total per device size and locale

#### 14. Privacy Policy & Terms of Service

##### 14a. Privacy Policy Page

- A privacy policy must be accessible via URL and the URL must be live
- Check for: `privacy_policy_url` in project config, URL in Info.plist, URL in app settings
- Also check: if a privacy policy markdown/HTML file exists in the repo (e.g., `docs/privacy-policy.md`, `web/privacy.html`)
- **Critical if**: No privacy policy URL or document found anywhere in the project
- **Method**: Grep for "privacy" in config files, check for policy documents

##### 14b. Terms of Service

- If app has subscriptions or user accounts: ToS is required
- Check for: ToS URL in project config, ToS document in repo
- **Critical if**: App has subscriptions/accounts but no ToS found
- **Method**: Grep for "terms" in config files, check for ToS documents

##### 14c. Policy Accessibility

- Privacy policy and ToS must be accessible from within the app (not just the store listing)
- Check: settings page, paywall page, or onboarding for links to policy/ToS
- **High if**: Policy exists but is not linked from within the app
- **Method**: Grep presentation layer for privacy/terms URL references

#### 15. Store Listing Metadata

##### 15a. App Description

- Check for store description text in repo (e.g., `store_assets/description.txt`, `metadata/en-US/full_description.txt`, `fastlane/metadata/`)
- **Critical if**: No app description found in repo
- **High if**: Description is placeholder text or under 100 characters
- **Method**: Glob for description files, read content

##### 15b. Short Description / Subtitle

- iOS: Subtitle (30 chars max)
- Android: Short description (80 chars max)
- **High if**: Not found in repo
- **Method**: Glob for short description / subtitle files

##### 15c. Keywords

- iOS: Keywords field (100 chars max, comma-separated)
- **Medium if**: No keywords file found
- **Method**: Glob for keywords file

##### 15d. What's New / Release Notes

- Text for the current version's "What's New" section
- **High if**: No release notes found for current version
- **Method**: Check for `CHANGELOG.md`, `metadata/en-US/changelogs/`, `fastlane/metadata/en-US/release_notes.txt`

##### 15e. Category Selection

- Verify app category is documented (even if set in store console)
- **Low if**: No category documented in repo
- **Method**: Grep for category references

#### 16. App Icons & Branding Assets

##### 16a. App Icon — All Required Sizes

- iOS: Check `ios/Runner/Assets.xcassets/AppIcon.appiconset/Contents.json` for a 1024x1024 image.
- A single 1024x1024 image is enough for iOS and iPadOS because Xcode generates the other sizes, and per-size images (20, 29, 40, 58, 60, 76, 80, 87, 120, 152, 167, 180) are needed only when the asset catalog uses "All Sizes".
- Android: Check `android/app/src/main/res/mipmap-*/ic_launcher.png` for all densities (mdpi, hdpi, xhdpi, xxhdpi, xxxhdpi)
- **Critical if**: Missing 1024x1024 App Store icon
- **High if**: Asset catalog uses "All Sizes" and any size is missing, or any Android density is missing
- **Method**: Read Contents.json, glob mipmap directories

##### 16b. Feature Graphic (Android)

- Google Play requires a feature graphic (1024x500)
- Check: `store_assets/feature_graphic.png` or `metadata/en-US/images/featureGraphic.png`
- **High if**: No feature graphic found
- **Method**: Glob for feature graphic patterns

##### 16c. Promotional Assets

- Check for any promotional banners, promotional text, or promo video URLs
- **Low if**: No promotional assets (not required, but recommended)
- **Method**: Glob for promo asset directories
- iOS creative assets (product page header and search results), when present: check the size against Apple's creative assets specifications and the content against guideline 2.3.14 and Apple's asset best practices.
- Creative assets must not include inappropriate content, references to other apps with an intent to mislead, unverifiable product claims, or specific or discounted pricing information.
- Apple's best practices also ask for no website URLs or copyright symbols, no logos or references to other platforms or marketplaces, and a 4+ age rating even if the app's rating is higher.
- **High if**: A creative asset breaks one of these content rules
- **Low if**: An iOS 27 app has no header or search result creative asset
- App previews, when present: 15 to 30 seconds, at most 30 fps, `.mov`, `.m4v` or `.mp4` for H.264 or `.mov` for ProRes 422 HQ, and at most 500 MB.
- Preview resolution is 886 x 1920 portrait or 1920 x 886 landscape for iPhone Duo and the Dynamic Island and Face ID classes, 1080 x 1920 for Home Button large, and 750 x 1334 for Home Button medium.
  Apple says to use the accepted resolution, not the device resolution.
- **Medium if**: A preview file is outside these limits

#### 17. Adaptive Icon (Android)

- Modern Android requires adaptive icon (`ic_launcher_foreground.xml` and `ic_launcher_background.xml`)
- **Medium if**: No adaptive icon configured (only raster icons)
- **Method**: Check for `mipmap-anydpi-v26/ic_launcher.xml`

### Cross-Platform

#### 18. Age Rating Alignment

- If app has user-generated content, social features, or health data: may require higher age rating
- **Medium if**: App has health features, or social or UGC features that do not meet the social media capabilities trigger below - flag for manual age rating review
- **Method**: Check for health SDK, social features, UGC indicators
- Apple's news "Introducing Time Allowances" (8 June 2026, read 2026-11-18) says the age rating questionnaire asks whether the app or game includes social media capabilities.
  Apple defines them as the ability to "redistribute, amplify, or interact with user-generated content through a social feed or similar discovery method that visibly spreads content to many users".
  Answering yes places the app in the Social Media Time Allowance category with a minimum age rating of 13+.
  If the capabilities are disabled for users under 13, the app stays out of that category for them and must use the Declared Age Range API at a minimum.
  Since September 2026 the question must be answered to submit new versions or updates.
- **High if**: The app has a feed or similar discovery method that visibly spreads user content to many users, and the verification notes do not record the questionnaire answer
  An app that meets this trigger is scored High here and not Medium.
- Direct messages and chat rooms are not in Apple's wording, so treat them as inference and score them Medium for manual review.
- **Method**: Grep for feed, follower and share-to-many code, and confirm the answer in App Store Connect, because the questionnaire answer is not in the repo and the check stays manual

#### 19. Deprecated APIs

- Check for usage of deprecated Flutter/platform APIs that stores may flag
- **Medium if**: Deprecated API usage detected
- **Method**: Run `flutter analyze` and check for deprecation warnings (cross-reference with Testing phase)
- Native Apple: build with the current SDK and read the deprecation warnings, because Guideline 2.5.1 says to "phase out any deprecated features, frameworks or technologies that will no longer be supported in future versions of an OS" (App Review Guidelines, read 2026-12-02).

#### 20. Fetched Guideline Cross-Reference

- After fetching latest guidelines, scan for any sections that mention keywords related to the app's detected features
- Example: If app uses health data, search guidelines for "health" sections and flag any requirements
- **Medium if**: Relevant guideline section found that isn't covered by above checks — flag for manual review
- **Method**: Keyword search against indexed guidelines using detected features as queries

## Native Swift and Kotlin projects

For native Apple and Android projects the Flutter methods above map as follows.
Full detail is in [native-projects.md](../references/native-projects.md).

Replace pubspec checks with `Package.resolved`, `project.yml`, `Info.plist`, `PrivacyInfo.xcprivacy`, `AndroidManifest.xml` and Gradle files.
Purchases are StoreKit 2 (`Transaction.updates`, `AppStore.sync()` for restore) and Google Play Billing.
A Mac app distributed outside the App Store skips the Mac App Store checks and needs Developer ID signing, hardened runtime, notarization and a stapled ticket instead.
Android `targetSdk` is read directly from `app/build.gradle.kts`.
Crash cross-reference uses a release `xcodebuild build` and `./gradlew :app:lintDebug`.

## Severity Rules Summary

| Check                                    | Critical | High | Medium | Low |
| ---------------------------------------- | -------- | ---- | ------ | --- |
| Missing privacy descriptions             | X        |      |        |     |
| No privacy policy anywhere               | X        |      |        |     |
| No ToS (subscription/account app)        | X        |      |        |     |
| Tracking without ATT                     | X        |      |        |     |
| Social login without 4.8 login option    | X        |      |        |     |
| No in-app account deletion               | X        |      |        |     |
| Missing privacy manifest                 | X        |      |        |     |
| Xcode/SDK or deployment target too old   | X        |      |        |     |
| Broad media permission without core need | X        |      |        |     |
| No restore purchases                     | X        |      |        |     |
| External payment for digital goods       | X        |      |        |     |
| Bundle ID contains "example"             | X        |      |        |     |
| targetSdkVersion too low                 | X        |      |        |     |
| No screenshots in repo                   | X        |      |        |     |
| Empty screenshots directory              | X        |      |        |     |
| No app description in repo               | X        |      |        |     |
| Missing 1024x1024 App Store icon         | X        |      |        |     |
| Default app icon                         |          | X    |        |     |
| Default launch screen                    |          | X    |        |     |
| Display name is "Runner"                 |          | X    |        |     |
| WebView wrapper                          |          | X    |        |     |
| Over-requested permissions               |          | X    |        |     |
| Missing data safety                      |          | X    |        |     |
| Native libraries not 16 KB aligned       |          | X    |        |     |
| < 3 screenshots per device               |          | X    |        |     |
| Half or fewer screenshots show the app   |          | X    |        |     |
| Creative asset breaks a content rule     |          | X    |        |     |
| No feature graphic (Android)             |          | X    |        |     |
| Missing icon sizes                       |          | X    |        |     |
| No release notes for version             |          | X    |        |     |
| Policy not linked in app                 |          | X    |        |     |
| No short description/subtitle            |          | X    |        |     |
| Placeholder description                  |          | X    |        |     |
| SDK auto-review flag without review note |          | X    |        |     |
| Age rating review needed                 |          |      | X      |     |
| Deprecated APIs                          |          |      | X      |     |
| No adaptive icon (Android)               |          |      | X      |     |
| App preview outside spec limits          |          |      | X      |     |
| No keywords file                         |          |      | X      |     |
| New guideline section (manual)           |          |      | X      |     |
| No promotional assets                    |          |      |        | X   |
| No category documented                   |          |      |        | X   |

## Output Format

```text
file:line | severity | check_name | description | auto_fixable: no | fix_action: {description}
```

Note: Many store compliance findings require manual action or explicit user confirmation (App Store Connect config, Play Console forms, legal/policy declarations, or design decisions). The skill flags them and routes Play automation to the installed Google Play Console tooling where possible.

## Guideline Cache

After a successful fetch, save a summary to `references/store-guidelines-cache.md`:

```markdown
# Store Guidelines Cache

## Last Fetched

- Apple: {date}
- Google: {date}

## Apple Key Sections (summary of current version)

{condensed key requirements}

## Google Key Sections (summary of current version)

{condensed key requirements}

## Change Log

- {date}: {new/changed section detected}
```

This allows the skill to detect when guidelines change between runs.
