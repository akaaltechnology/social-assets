# Akaal Technology social media playbook

Read this before making or scheduling any Akaal Technology post. The people version of this playbook, with the top 10 accounts to follow, is the Claude doc "Akaal Technology social media memory and playbook" (https://claude.ai/artifact/UdRXhwXMKsW2GtSyiogapV).

## Channels (Postiz connector in Claude)

| Channel | Postiz integration id | Notes |
| --- | --- | --- |
| Facebook Page | `cmxow3n3o0001o47karhx0bf3` | settings: `post_type: post`, `made_with_ai: false` |
| Instagram | `cmxow5b6d0003o47kfwdyyjl3` | needs an image or video; same settings as Facebook |
| LinkedIn page | `cmxp3bvdz0001qu7yirdg5vec` | up to 3,000 characters |
| YouTube | `cmxqajxzw0001p07d1p9nbvu2` | video only (Shorts: vertical, under 60 seconds) |

Google Business and X are not connected yet.

## Audience and voice

- Business owners anywhere, not only in the Fraser Valley. Do not write local-only posts.
- Plain English, friendly, honest. No hype, no invented statistics, clients or testimonials.
- Phone number is always written `+1 833 356 0911`. Website: akaaltechnology.com.
- Every image gets alt text describing what it shows (Postiz `attachments[].alt`).
- Put the main search words in the first line of the caption (Instagram and LinkedIn search read captions); keep hashtags to 3 or 4 specific ones.
- Run every caption through the humanizer rules and `instagram-agent/ig-human` (`humanize.py`, `detect.py`). It must PASS. No em dashes, 3 to 4 hashtags, one clear call to action.

## Content pillars (weekly mix)

Cyber safety 25%, tech news explained 20%, websites and Google 20%, AI and tools 15%, our work 10%, community 10%. At least 2 Reels a week (posted to Instagram, Facebook and YouTube Shorts).

Shorts and Reels: our own voiceover and graphics. Never repost clips from podcasts or interviews. Quote big-tech news as on-screen text with the source named.

## Video tools (all free, installed Dec 2026)

- HyperFrames (github.com/heygen-com/hyperframes, Apache 2.0): `npm i -g hyperframes`; render HTML compositions to MP4 (`npx hyperframes render`). Reels are 1080 x 1920 in the brand template.
- Pronunciation: Akaal is said "uh-KAAL" (Akal). Kokoro gets it wrong from text, so voice it with phonemes: replace `ˈækɑːl` with `əkˈɑːl` and call `create(..., is_phonemes=True)`.
- Kokoro voice (github.com/hexgrad/kokoro, Apache 2.0) through `kokoro-onnx`; model files from github.com/thewh1teagle/kokoro-onnx releases (`kokoro-v1.0.onnx`, `voices-v1.0.bin`).
- Captions: timed per line from the Kokoro audio. faster-whisper (github.com/SYSTRAN/faster-whisper) is installed but its models need huggingface.co, which this workspace blocks.
- FFmpeg for joining audio and video. MoneyPrinterTurbo (github.com/harry0703/MoneyPrinterTurbo) and Remotion (github.com/remotion-dev/remotion, free up to 3 people) are installed as backups.

## Post template (`template/`)

- `template.html` + `render.py` + `logo.png`. Example data: `example-posts.json`.
- Render: `python3 template/render.py posts.json out/` makes two files per post: `<name>.jpg` (1080 x 1350 feed post) and `<name>-story.jpg` (1080 x 1920 Story, content kept clear of the top 230 px and bottom 330 px).
- Fixed layout: small logo top left, coloured topic tag top right, kicker + headline, a large picture panel with a realistic example (mockups: `email`, `notifs`, `sms` text message, `gprofile` Google Business Profile card; add new types as needed), three points with icons, a call-to-action button, navy footer with website and phone.
- Every post needs a realistic example picture and a call-to-action button. Do not repeat the same message twice on one graphic.
- Call to action: the graphic's button is not clickable (Facebook and Instagram allow clickable buttons only on ads and profiles). Button text always asks for contact ("Book a free website check", "Call for a free security check"), never "save" or "share". The caption repeats it: "Call +1 833 356 0911 or tap Call on our profile." Story captions start with "STORY:".
- Profile buttons (owner sets once): Facebook Page "Call now" action button with +1 833 356 0911; Instagram contact options (phone, email) shown; LinkedIn page "Contact us" button to akaaltechnology.com.
- Dark theme: add `"theme": "dark"` to a post to match the Reels' navy look (owner approved Dec 2026). The logo sits straight on the dark background, never in a white box.
- Topic tags: `cyber`, `news`, `web`, `ai`, `work`, `community`.

## Publishing flow

1. Render the image and save it to `posts/YYYY-MM-DD/<name>.jpg` in this repo; commit and push to `main`.
2. Upload to Postiz with `uploadFromUrlTool` using `https://raw.githubusercontent.com/akaaltechnology/social-assets/main/posts/YYYY-MM-DD/<name>.jpg`.
3. Schedule with `integrationSchedulePostTool` as `draft`, with alt text on the image.
   Every post is also shared as a Story on Instagram and Facebook (`post_type: story`, the `-story.jpg` image) at the same time. Story images carry a call-to-action button; a clickable link sticker cannot be added through Postiz, so the button is visual and the caption/profile carries the link and phone.
4. The owner approves in Postiz. Never publish without the owner's approval.

Share kit (owner asked for it with every post, Dec 2026): for each post write `posts/YYYY-MM-DD/share-kit.md` with (1) a personal LinkedIn version in the owner's first-person voice (a short story or observation, then the tip, then "message me or call +1 833 356 0911"), (2) a WhatsApp Status line for the image or Reel, and (3) a WhatsApp group message only for groups where business tips are welcome. Captions pass the humanizer check. Send the kit to the owner with the week's posts.

Reach routine: owner reshares from personal LinkedIn and Facebook, gets 5 to 10 early likes and comments in the first hour, replies to every comment within the hour, and spends 15 minutes a day commenting on the accounts to follow. 2 to 3 Reels a week. Instagram Trial Reels switched on manually in the app.

Tuesday = weekly tech news (owner's rule, Dec 2026): one carousel of the week's tech stories that matter to business owners (cover with the list, one slide per story with what happened, a story graphic, "What it means for you", source and date, then a call-to-action slide), rendered with `template/render_carousel.py slides.json out/`, plus a matching Reel of the same stories. Only stories checked against a named source; say who reported it.

Posting times (Pacific): weekdays 7:30 am for posts, 6:00 pm for weekend Reels.

## Accounts to learn from (checked Dec 2026)

@cybersecuritygirl, @kurtthecyberguy, @getcybersafe (Instagram); Rachel Tobac (LinkedIn); @tony_does_local_seo, @darrenshawseo (Instagram); Google Search Central (YouTube); @therundownai (Instagram); Futurepedia (YouTube @futurepedia_io); @plainenglishtech (Instagram, small IT company peer).
Hooks that work: quote the scam on screen; big hack, small-business lesson; POV humour; numbered series; "Comment KEYWORD" for a free guide.

## Log

- 2026-12-18: Welcome post published on Facebook, Instagram and LinkedIn.
- 2026-12-18: Welcome Story published on Instagram and Facebook.
- 2026-12-19 and 2026-12-20: delivery text scam and Google profile check posts saved as drafts (Facebook, Instagram, LinkedIn, plus Stories).
- 2026-12-21: holiday closing checklist post (dark theme) scheduled 6:00 am Pacific on Facebook, Instagram, LinkedIn plus 2 Stories; 2-step verification Reel v2 (real incidents) scheduled 6:00 pm on Instagram, Facebook, YouTube Shorts.
- 2026-12-22: Nestlé breach carousel (7 slides) scheduled 7:00 am Pacific on Instagram, Facebook, LinkedIn plus 2 Stories, with alt text on every slide. Tech news carousel and Reel built (posts/2026-12-22) but not scheduled.
- 2026-12-26: Marketplace Seller launch (free Claude skill, repo akaaltechnology/marketplace-seller): Facebook, Instagram, LinkedIn plus 2 Stories saved as drafts for 7:30 am Pacific. Launch kit in posts/2026-12-26/share-kit.md.
