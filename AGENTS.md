# Start here — instructions for any AI operator

## What this repository is
This is the production repository for the **AI Frontline** YouTube channel: video scripts, production rules, assembly code, upload text, and thumbnails. Every video has an English and a Chinese version. The repository is **public by design**, so any AI assistant can review it.

## Read first, in this order
1. [docs/handover-from-grok.md](docs/handover-from-grok.md) — how the videos were actually produced. Follow its status labels: VERIFIED, PLANNED, EXPERIMENTAL.
2. [docs/video-workflow.md](docs/video-workflow.md) — Paula's current production rules. These override older plans and saved drafts.
3. [docs/creator-rules.md](docs/creator-rules.md) — viewer-first rules and lessons from Paula's corrections. Run its final check before showing anything.

Optional: [docs/decision-check.md](docs/decision-check.md) for reviewing a decision.

## Approval gates
1. **Script approval:** for every new project, give Paula the script to review until she approves it. Never generate any video until she clearly says to.
2. **No unapproved renders:** don't render, batch-produce, or redo videos without her OK, and don't spend credits on separate test videos. Don't redo finished videos; apply fixes only to new ones.
3. **Long video first:** build the long video first, then cut the Shorts from it.
4. **Final video approval:** show Paula the finished video. Nothing is uploaded, published, or sent without her explicit approval.
5. Before uploading, switch to the AI Frontline channel. Set YouTube's altered content / AI-use option to Yes.

## Keep this public repository free of personal information
Nothing personal goes into this public repository: no credentials, API keys, tokens, signed URLs, avatar or voice IDs, account details, emails, phone numbers, addresses, health or family information, or original footage and recordings. Scan every change before committing it.

Private avatar and voice IDs live in Paula's private my-life-os repository, `config/ai-frontline-ids.md`. Code in this repository reads them from environment variables or from a local config file that is not committed. API keys come from environment variables or the provider's dashboard.

## Provider-neutral design
Production code calls provider-neutral interfaces, such as `generate_voice(script, language, voice_profile)` and `generate_avatar(...)`. **Never call a vendor directly** from the production pipeline. Put each vendor behind an adapter that implements the interface, so a provider can be replaced without rewriting the pipeline. The HeyGen and ElevenLabs details in the handover describe what was used or considered in the past; they are adapter details, not the interface.
