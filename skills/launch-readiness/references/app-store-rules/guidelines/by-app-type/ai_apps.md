# Checklist: AI-Powered / Generative AI Apps

Guidelines specifically applying to apps that use AI services (ChatGPT, Gemini, Claude, etc.), generative AI, or deep synthesis technology.

## Critical (Will Reject)

- [ ] **5 (China DST)** — If distributing in China: remove all references to OpenAI, ChatGPT, GPT, Gemini, Claude, Anthropic, Midjourney, DALL-E from metadata
- [ ] **5 (China DST)** — If distributing in China: suppress AI functionality or obtain MIIT license
- [ ] **1.1.6** — No false information or misleading AI capabilities (e.g., "AI doctor")
- [ ] **1.4.1** — AI health advice: must include medical disclaimers; can't substitute for professional diagnosis
- [ ] **2.3.1** — All AI features documented in review notes; no hidden AI capabilities

## Important (Common Rejections)

- [ ] **2.1** — Review notes MUST proactively state whether AI is on-device or cloud-based. Apple will ask "Does your app use third-party AI?" — answer it upfront
- [ ] **2.1** - If on-device AI (the on-device FoundationModels `SystemLanguageModel`, Core ML, MLX): state explicitly that no user data is sent to any server
- [ ] **2.1** - If the app uses the on-device `SystemLanguageModel`: Apple says "Before you use the model, you need to verify its availability" and that "Model availability depends on whether the device and region supports Apple Intelligence" (Apple page, read 2026-11-19).
      Check that the code reads `SystemLanguageModel.default.availability` and hides the feature or gives another path when the model is not available, and name the device requirement in the review notes.
- [ ] **2.1** - If the app uses `PrivateCloudComputeLanguageModel` (iOS 27 and later, Apple page read 2026-10-22): requests run on Apple's Private Cloud Compute servers, so the on-device "no data leaves the device" statement does not apply to those requests.
      Our recommendation, not stated on Apple's page: cover this in the App Privacy answers and the privacy policy, and say in the review notes that requests run on Apple's Private Cloud Compute and that no third-party server is used.
- [ ] **2.1** — If third-party AI (OpenAI, Google, etc.): list which personal data is sent, and confirm explicit user consent exists in the UI
- [ ] **2.1** — If local model download (MLX, Core ML from remote): clarify that only model weights are downloaded, no user data is transmitted
- [ ] **5.2.5** — Don't use "GPT", "ChatGPT", "OpenAI", "Gemini" as part of app name unless you are the brand owner
- [ ] **2.3.7** — Don't keyword-stuff with AI brand names (ChatGPT, GPT-4, Gemini, etc.)
- [ ] **1.2** — If AI generates user-facing content: implement content moderation/filtering
- [ ] **5.1.1** — Disclose AI data processing in privacy policy
- [ ] **2.5.14** — Explicit consent required for AI processing of user recordings/inputs
- [ ] **5.1.1(iii)** — Data minimization: don't send more data to AI than necessary
- [ ] **3.1.1** — AI features/credits unlocked via IAP (not external payment for digital content)

## China Storefront Specific

Banned AI terms in metadata for China (all locales, not just zh-Hans):

- `ChatGPT`, `GPT-4`, `GPT-4o`, `GPT`
- `OpenAI`
- `Gemini`, `Bard` (Google)
- `Claude`, `Anthropic`
- `Midjourney`, `DALL-E`, `DALL·E`
- `Copilot` (in AI context)
- `Stable Diffusion` (cloud API context)

### Options

1. **Remove references** → Use "AI-powered" / "smart assistant" generically
2. **Exclude China** → Deselect China mainland in App Store Connect
3. **Obtain compliance** → Get MIIT license for DST services
