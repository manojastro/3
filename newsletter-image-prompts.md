# Service Desk AI Newsletter: ChatGPT Image Prompts (6 Approaches)

Each prompt below is self-contained. Copy one whole prompt into ChatGPT (image generation) and run it.

| # | Approach | Look |
|---|---|---|
| 1 | Chat-Bubble Stories | Five stacked cards, each told as a short chat |
| 2 | Bento Grid | Modern tile grid, keynote-style |
| 3 | Channel Hub | Central "Service Desk AI" hub with five channels around it |
| 4 | Before vs With AI | Side-by-side comparison rows |
| 5 | Magazine | Editorial newsletter with a cover story |
| 6 | New Joiner's First Week | Monday-to-Friday journey timeline |

**Tips for clean results**
- Run each prompt in a **new chat** so styles don't bleed between approaches.
- Image models can misspell dense text. Check every word and number. If something is wrong, use the **fix-up prompts** at the end. Don't regenerate from scratch.
- If an image comes out crowded, use the **two-part split prompt** at the end.
- These prompts contain internal metrics. Check your company policy before pasting them into an external tool.

---

## PROMPT 1: Chat-Bubble Stories

```
Create a professional, minimalist corporate newsletter as a single portrait image (1024 x 1536, 2:3). Theme: "AI support in action", where each AI is shown as a short chat conversation.

STYLE
- Clean, flat, modern corporate design. Generous whitespace. Calm and premium, like a Fortune 500 internal communications piece.
- Background: off-white #F7F8FA. Cards: white #FFFFFF with 1px border #E5E8EE and 14px rounded corners. Very soft shadow or none.
- Colours (use only these): navy #0B1F3A for headings, slate grey #5B6575 for body text, one accent blue #2F6FED, success green #16A34A only for check marks. User chat bubbles light grey #EEF0F4. AI chat bubbles very light blue #EAF1FF.
- Typography: one clean sans-serif family (Inter / Helvetica style). Clear hierarchy: title large and bold, card titles medium bold, body regular. All text crisp and legible.
- Icons: simple thin line icons with the same stroke weight, in accent blue (chat bubble, phone, ticket, headset/engineer, shield/radar).
- Strict alignment on an even grid with equal margins (about 48px) and equal spacing between cards.

LAYOUT (top to bottom)
1. Header: title, subtitle, then a one-line intro. Thin accent-blue line under the header.
2. Five full-width story cards stacked vertically. Each card has:
   - Top row: line icon + AI name (bold) + tagline (grey, smaller)
   - A user chat bubble (light grey, right-aligned) with the user's words
   - An AI reply bubble (light blue, left-aligned) with the AI's response
   - An outcome line with a green check mark
   - A small stats footer in grey, separated by a thin divider
3. "THE IMPACT SO FAR": a row of 4 equal stat blocks, each with a big bold number in navy and a small grey label.
4. "COMING NEXT": a compact 5-row list. Each row is a bold channel label followed by short items separated by " · ".
5. Footer line, centred, in italic grey.

EXACT TEXT (render exactly as written, nothing added or removed)
Title: "Service Desk AI Initiatives 2026 & Their Impact"
Subtitle: "Faster fixes. Fewer steps. Help that fits your issue."
Intro: "AI now powers every service desk channel: chat, phone, tickets, engineers and even your device in the background."

Card 1: "1C AI Assistant" | "One chat for IT, HR and finance help"
User: "I need VS Code."
AI: "Here's the request form. Submit it right here."
Outcome: "Raised in seconds, no portal switching"
Stats: "2,330 users in Phase 1 · 39 Nexthink fix scripts"

Card 2: "Genesys AI Helpline" | "Say it once, fixed on the call"
User: "I'm locked out."
AI: "OTP sent. Your account is unlocked."
Outcome: "Fixed during the call"
Stats: "3 on-call fixes: unlock, password, MFA · 38 keypad options kept"

Card 3: "Engage AI" | "A fix suggested the moment you raise a ticket"
User: "I can't hear my teammates on calls."
AI: "Audio driver issue found. Update it in one click."
Outcome: "Back on the call in minutes"
Stats: "13 service offerings · Solution accuracy 22% → 32%"

Card 4: "Expert Co-Resolve" | "Your engineer has the answer from the start"
User: "My Outlook won't sync."
AI: "Engineer, here's the step-by-step resolution plan."
Outcome: "Fixed on the first attempt"
Stats: "7 min faster per ticket · 1,000+ solutions, 75% accurate"

Card 5: "Proactive AI" | "Issues fixed before you notice"
User: "No ticket raised."
AI: "Oversized browser cache found and cleared."
Outcome: "Laptop runs smoother"
Stats: "~1.4K fewer requests every month"

Section: "THE IMPACT SO FAR"
"79%" - "endpoint chats resolved by AI"
"187" - "issues you can just say on the helpline"
"111+ TB" - "browser cache cleared"
"~13K" - "fewer manual tickets"

Section: "COMING NEXT"
"Chat: All-user rollout · ARIYA endpoint insights · Intune & ServiceNow requests"
"Phone: Nexthink scripts from calls · VPN/Zscaler health checks · Voice ticket status"
"Tickets: Nexthink remote actions · Conversational hardware & software requests"
"Engineers: Real-time KB tips · Worklog analysis · AD, Intune & Nexthink"
"Proactive: Crash alerts with driver updates · Teams crash fixes · Office repair"

Footer: "Less time fixing, more time doing. Chat, call or raise a ticket: AI is ready to help."

STRICT RULES
- Render every word and number exactly as given, with correct spelling. No extra text, placeholder text, lorem ipsum, invented numbers, dates, logos, QR codes, watermarks or brand marks.
- No robots, glowing brains, circuit boards, neon, holograms, sci-fi or stock-photo people.
- No gradients (except a barely visible one), no 3D, no clutter, no decorative blobs.
- Keep every element aligned. Equal card widths, equal spacing, nothing overlapping or cut off at the edges.
```

---

## PROMPT 2: Bento Grid

```
Create a professional, minimalist corporate newsletter as a single portrait image (1024 x 1536, 2:3) in a modern "bento grid" layout: a tidy grid of rounded tiles of different sizes, like an Apple keynote summary slide.

STYLE
- Flat, clean, premium. Lots of breathing room inside every tile.
- Background: off-white #F7F8FA. Tiles: white #FFFFFF, 16px rounded corners, 1px border #E5E8EE, no heavy shadows. Gaps between tiles: equal, about 16px.
- Colours (use only these): navy #0B1F3A headings and big numbers, slate grey #5B6575 body text, accent blue #2F6FED for icons and small highlights, success green #16A34A only for check marks. Stat tiles use a very light blue fill #EAF1FF to stand out.
- Typography: one sans-serif family (Inter / Helvetica style). Big bold numbers, medium bold tile titles, small regular body text. Everything crisp and legible.
- Icons: thin line icons, same stroke weight, accent blue.

LAYOUT (4-column grid, top to bottom)
Row A: Header tile spanning all 4 columns, with the title, subtitle and intro.
Row B: "1C AI Assistant" tile (2 columns wide) | "Genesys AI Helpline" tile (2 columns wide)
Row C: "Engage AI" tile (2 columns wide) | "Expert Co-Resolve" tile (2 columns wide)
Row D: "Proactive AI" tile spanning all 4 columns
Row E: 4 small stat tiles, one per column, light blue fill, each with a huge number and a small label. Small heading above this row: "THE IMPACT SO FAR".
Row F: "COMING NEXT" tile spanning all 4 columns, with a compact 5-line list.
Row G: Footer text centred below the grid, in italic grey.

Each AI tile contains: line icon + bold name, grey tagline, a quote line in italic, a result line with a green check mark, and a small grey stats line at the bottom.

EXACT TEXT (render exactly as written, nothing added or removed)
Title: "Service Desk AI Initiatives 2026 & Their Impact"
Subtitle: "Faster fixes. Fewer steps. Help that fits your issue."
Intro: "AI now powers every service desk channel: chat, phone, tickets, engineers and even your device in the background."

Tile "1C AI Assistant" | "One chat for IT, HR and finance help"
Quote: "I need VS Code."
Result: "Request raised in the chat in seconds"
Stats: "2,330 users in Phase 1 · 39 Nexthink fix scripts"

Tile "Genesys AI Helpline" | "Say it once, fixed on the call"
Quote: "I'm locked out."
Result: "Account unlocked during the call"
Stats: "3 on-call fixes: unlock, password, MFA · 38 keypad options kept"

Tile "Engage AI" | "A fix suggested the moment you raise a ticket"
Quote: "I can't hear my teammates on calls."
Result: "One-click audio driver fix, back in minutes"
Stats: "13 service offerings · Solution accuracy 22% → 32%"

Tile "Expert Co-Resolve" | "Your engineer has the answer from the start"
Quote: "My Outlook won't sync."
Result: "Ready resolution plan, fixed on the first attempt"
Stats: "7 min faster per ticket · 1,000+ solutions, 75% accurate"

Tile "Proactive AI" | "Issues fixed before you notice"
Quote: "No ticket raised."
Result: "Oversized browser cache cleared automatically, laptop runs smoother"
Stats: "~1.4K fewer requests every month"

Heading: "THE IMPACT SO FAR"
"79%" - "endpoint chats resolved by AI"
"187" - "issues you can just say on the helpline"
"111+ TB" - "browser cache cleared"
"~13K" - "fewer manual tickets"

Tile "COMING NEXT"
"Chat: All-user rollout · ARIYA endpoint insights · Intune & ServiceNow requests"
"Phone: Nexthink scripts from calls · VPN/Zscaler health checks · Voice ticket status"
"Tickets: Nexthink remote actions · Conversational hardware & software requests"
"Engineers: Real-time KB tips · Worklog analysis · AD, Intune & Nexthink"
"Proactive: Crash alerts with driver updates · Teams crash fixes · Office repair"

Footer: "Less time fixing, more time doing. Chat, call or raise a ticket: AI is ready to help."

STRICT RULES
- Render every word and number exactly as given, with correct spelling. No extra text, placeholder text, invented numbers, dates, logos, QR codes, watermarks or brand marks.
- No robots, glowing brains, circuit boards, neon, holograms, sci-fi or stock-photo people.
- No 3D, no strong gradients, no clutter. Tiles perfectly aligned to the grid with equal gaps, nothing overlapping or cut off.
```

---

## PROMPT 3: Channel Hub

```
Create a professional, minimalist corporate newsletter as a single portrait image (1024 x 1536, 2:3). Theme: "Every channel, one AI layer", shown as a hub-and-spoke diagram.

STYLE
- Flat, clean, corporate infographic. Generous whitespace. Calm and premium.
- Background: off-white #F7F8FA. Cards: white #FFFFFF, 14px rounded corners, 1px border #E5E8EE.
- Colours (use only these): navy #0B1F3A headings and hub, slate grey #5B6575 body text, accent blue #2F6FED for spokes, icons and highlights, success green #16A34A only for check marks.
- Typography: one sans-serif family (Inter / Helvetica style), clear hierarchy, crisp and legible.
- Icons: thin line icons, same stroke weight, accent blue.

LAYOUT (top to bottom)
1. Header: title, subtitle and intro, centred.
2. Hub diagram (upper-middle, about 55% of the height):
   - Centre: a navy circle with white text "Service Desk AI".
   - Five thin accent-blue spokes from the circle to five compact cards arranged evenly around it: top-left, top-right, bottom-left, bottom-right and bottom-centre.
   - Each card has: line icon + channel label in small caps (CHAT / PHONE / TICKET / ENGINEER / BEFORE YOU ASK), bold AI name, one result line with a green check mark, and a small grey stats line.
3. "THE IMPACT SO FAR": 4 equal stat blocks in a row, each with a big bold navy number and a small grey label.
4. "COMING NEXT": a compact 5-row list.
5. Footer line, centred, in italic grey.

EXACT TEXT (render exactly as written, nothing added or removed)
Title: "Service Desk AI Initiatives 2026 & Their Impact"
Subtitle: "Faster fixes. Fewer steps. Help that fits your issue."
Intro: "However you reach us, AI is already working on your issue."
Hub: "Service Desk AI"

Card CHAT: "1C AI Assistant"
Result: "'I need VS Code' → raised in the chat in seconds"
Stats: "2,330 users · 39 fix scripts"

Card PHONE: "Genesys AI Helpline"
Result: "'I'm locked out' → unlocked during the call"
Stats: "Unlock, password & MFA fixed on the call"

Card TICKET: "Engage AI"
Result: "'No audio' → one-click driver fix"
Stats: "13 service offerings · Accuracy 22% → 32%"

Card ENGINEER: "Expert Co-Resolve"
Result: "Ready resolution plan → fixed first time"
Stats: "7 min faster per ticket · 1,000+ solutions"

Card BEFORE YOU ASK: "Proactive AI"
Result: "Browser cache cleared before you notice"
Stats: "~1.4K fewer requests a month"

Section: "THE IMPACT SO FAR"
"79%" - "endpoint chats resolved by AI"
"187" - "issues you can just say on the helpline"
"111+ TB" - "browser cache cleared"
"~13K" - "fewer manual tickets"

Section: "COMING NEXT"
"Chat: All-user rollout · ARIYA endpoint insights · Intune & ServiceNow requests"
"Phone: Nexthink scripts from calls · VPN/Zscaler health checks · Voice ticket status"
"Tickets: Nexthink remote actions · Conversational hardware & software requests"
"Engineers: Real-time KB tips · Worklog analysis · AD, Intune & Nexthink"
"Proactive: Crash alerts with driver updates · Teams crash fixes · Office repair"

Footer: "Less time fixing, more time doing. Chat, call or raise a ticket: AI is ready to help."

STRICT RULES
- Render every word and number exactly as given, with correct spelling. No extra text, placeholder text, invented numbers, logos, QR codes, watermarks or brand marks.
- No robots, glowing brains, circuit boards, neon, holograms, sci-fi or stock-photo people.
- Spokes are thin straight lines that don't cross any text. The cards are evenly spaced and the same size. Nothing overlaps or is cut off.
```

---

## PROMPT 4: Before vs With AI

```
Create a professional, minimalist corporate newsletter as a single portrait image (1024 x 1536, 2:3). Theme: a clear side-by-side comparison of the support experience "Before" and "With AI".

STYLE
- Flat, clean, corporate. Generous whitespace. Calm and premium.
- Background: off-white #F7F8FA. Rows: white #FFFFFF cards, 14px rounded corners, 1px border #E5E8EE.
- The "Before" column is muted: light grey fill #F0F1F4 with grey text #8A93A3 and a small grey clock icon.
- The "With AI" column is highlighted: very light blue fill #EAF1FF with navy text #0B1F3A and a small green check mark #16A34A.
- Other colours: navy #0B1F3A headings, slate grey #5B6575 body, accent blue #2F6FED icons. No other colours.
- Typography: one sans-serif family (Inter / Helvetica style), crisp and legible, clear hierarchy.
- Icons: thin line icons, same stroke weight.

LAYOUT (top to bottom)
1. Header: title, subtitle and intro.
2. Column headers above the rows: "BEFORE" (grey, left) and "WITH AI" (accent blue, right).
3. Five full-width comparison rows. Each row has:
   - A left label area: line icon + bold AI name + small grey tagline
   - The "Before" cell (muted)
   - A thin arrow →
   - The "With AI" cell (highlighted)
   - A small grey stats line under the row
4. "THE IMPACT SO FAR": 4 equal stat blocks, each with a big bold navy number and a small grey label.
5. "COMING NEXT": a compact 5-row list.
6. Footer line, centred, in italic grey.

EXACT TEXT (render exactly as written, nothing added or removed)
Title: "Service Desk AI Initiatives 2026 & Their Impact"
Subtitle: "Faster fixes. Fewer steps. Help that fits your issue."
Intro: "Same issues. A very different experience."

Row 1: "1C AI Assistant" | "One chat for IT, HR and finance help"
Before: "Separate portals for software, hardware and leave"
With AI: "Ask once in chat. VS Code request raised in seconds"
Stats: "2,330 users in Phase 1 · 39 Nexthink fix scripts"

Row 2: "Genesys AI Helpline" | "Say it once, fixed on the call"
Before: "Queue and menus for a password reset"
With AI: "Say 'I'm locked out'. Unlocked during the call"
Stats: "3 on-call fixes: unlock, password, MFA"

Row 3: "Engage AI" | "A fix suggested the moment you raise a ticket"
Before: "Wait for an agent to pick up the ticket"
With AI: "One-click audio driver fix as soon as you submit"
Stats: "13 service offerings · Solution accuracy 22% → 32%"

Row 4: "Expert Co-Resolve" | "Your engineer has the answer from the start"
Before: "Engineer checks with a lead first"
With AI: "Ready resolution plan. Fixed on the first attempt"
Stats: "7 min faster per ticket · 1,000+ solutions, 75% accurate"

Row 5: "Proactive AI" | "Issues fixed before you notice"
Before: "Slow browser for weeks, cause unknown"
With AI: "Cache cleared automatically. No ticket needed"
Stats: "~1.4K fewer requests every month"

Section: "THE IMPACT SO FAR"
"79%" - "endpoint chats resolved by AI"
"187" - "issues you can just say on the helpline"
"111+ TB" - "browser cache cleared"
"~13K" - "fewer manual tickets"

Section: "COMING NEXT"
"Chat: All-user rollout · ARIYA endpoint insights · Intune & ServiceNow requests"
"Phone: Nexthink scripts from calls · VPN/Zscaler health checks · Voice ticket status"
"Tickets: Nexthink remote actions · Conversational hardware & software requests"
"Engineers: Real-time KB tips · Worklog analysis · AD, Intune & Nexthink"
"Proactive: Crash alerts with driver updates · Teams crash fixes · Office repair"

Footer: "Less time fixing, more time doing. Chat, call or raise a ticket: AI is ready to help."

STRICT RULES
- Render every word and number exactly as given, with correct spelling. No extra text, placeholder text, invented numbers, logos, QR codes, watermarks or brand marks.
- No robots, glowing brains, circuit boards, neon, holograms, sci-fi or stock-photo people.
- All rows the same height and width. Before and With AI cells align perfectly in two clean columns. Nothing overlaps or is cut off.
```

---

## PROMPT 5: Magazine Newsletter

```
Create a professional, minimalist corporate newsletter as a single portrait image (1024 x 1536, 2:3) in an elegant editorial magazine style, like a premium company newsletter front page.

STYLE
- Editorial, refined and minimal. Generous margins (about 56px) and plenty of whitespace.
- Background: warm white #FBFAF7. Thin navy rules (1px) separate sections, newspaper style.
- Colours (use only these): navy #0B1F3A for masthead and headings, charcoal #2B2F36 body text, slate grey #6B7280 captions, one accent blue #2F6FED for small labels and icons, success green #16A34A only for check marks.
- Typography: headings in a modern serif (like Playfair Display / Georgia), body and labels in a clean sans-serif (like Inter). Clear hierarchy, crisp and legible.
- Icons: small thin line icons, accent blue, same stroke weight.

LAYOUT (top to bottom)
1. Masthead: a small caps label on top, then the large serif title, then the subtitle, with a thin navy rule above and below. Small issue label on the right.
2. Cover story (full width): small blue label "COVER STORY", large serif headline, a short standfirst, a pull-quote of the user's words in large italic serif, and a stats line.
3. A 2 x 2 grid of four feature articles separated by thin rules. Each has: small blue channel label, serif headline, a 2-line summary with a green check result, and a grey stats line.
4. "THE IMPACT SO FAR": 4 equal stat columns separated by thin vertical rules, each with a big serif number and a small sans-serif label.
5. "COMING NEXT": a compact 5-row list.
6. Footer line, centred, in italic.

EXACT TEXT (render exactly as written, nothing added or removed)
Top label: "SERVICE DESK NEWSLETTER"
Issue label: "2026 EDITION"
Title: "Service Desk AI Initiatives 2026 & Their Impact"
Subtitle: "Faster fixes. Fewer steps. Help that fits your issue."

Cover story label: "COVER STORY · CHAT"
Headline: "1C AI Assistant: one chat for IT, HR and finance help"
Standfirst: "Software requests, laptop fixes and leave, all inside a single chat. No portal switching."
Pull-quote: "I need VS Code."
Result: "Request raised in seconds"
Stats: "2,330 users in Phase 1 · 39 Nexthink fix scripts"

Article 1 label: "PHONE"
Headline: "Genesys AI Helpline: say it once, fixed on the call"
Summary: "Say 'I'm locked out' and the account is unlocked during the call."
Stats: "3 on-call fixes: unlock, password, MFA"

Article 2 label: "TICKETS"
Headline: "Engage AI: a fix the moment you raise a ticket"
Summary: "Audio not working? A one-click driver fix, back in minutes."
Stats: "13 service offerings · Accuracy 22% → 32%"

Article 3 label: "ENGINEERS"
Headline: "Expert Co-Resolve: the answer from the start"
Summary: "Engineers get a ready resolution plan and fix it first time."
Stats: "7 min faster per ticket · 1,000+ solutions"

Article 4 label: "BEFORE YOU ASK"
Headline: "Proactive AI: fixed before you notice"
Summary: "Oversized browser cache cleared automatically. No ticket needed."
Stats: "~1.4K fewer requests every month"

Section: "THE IMPACT SO FAR"
"79%" - "endpoint chats resolved by AI"
"187" - "issues you can just say on the helpline"
"111+ TB" - "browser cache cleared"
"~13K" - "fewer manual tickets"

Section: "COMING NEXT"
"Chat: All-user rollout · ARIYA endpoint insights · Intune & ServiceNow requests"
"Phone: Nexthink scripts from calls · VPN/Zscaler health checks · Voice ticket status"
"Tickets: Nexthink remote actions · Conversational hardware & software requests"
"Engineers: Real-time KB tips · Worklog analysis · AD, Intune & Nexthink"
"Proactive: Crash alerts with driver updates · Teams crash fixes · Office repair"

Footer: "Less time fixing, more time doing. Chat, call or raise a ticket: AI is ready to help."

STRICT RULES
- Render every word and number exactly as given, with correct spelling. No extra text, fake article body text, lorem ipsum, invented numbers, dates, logos, barcodes, QR codes, watermarks or brand marks.
- No photos, no robots, glowing brains, circuit boards, neon or sci-fi imagery.
- Strict column alignment with consistent rules and margins. Nothing overlaps or is cut off.
```

---

## PROMPT 6: New Joiner's First Week (Journey)

```
Create a professional, minimalist corporate newsletter as a single portrait image (1024 x 1536, 2:3). Theme: a new joiner's first week, shown as a vertical Monday-to-Friday journey timeline. Each day the new joiner meets a different issue and a different service desk AI, and gets fast support.

STYLE
- Flat, clean, modern corporate design. Generous whitespace. Warm but professional storytelling.
- Background: off-white #F7F8FA. Day cards: white #FFFFFF, 14px rounded corners, 1px border #E5E8EE, no heavy shadows.
- Colours (use only these): navy #0B1F3A headings, slate grey #5B6575 body text, accent blue #2F6FED for the timeline line, day badges and icons, success green #16A34A only for check marks. User chat bubbles light grey #EEF0F4. AI reply bubbles very light blue #EAF1FF.
- Typography: one sans-serif family (Inter / Helvetica style), clear hierarchy, crisp and legible.
- Icons: thin line icons, same stroke weight, accent blue.
- Near the title, one small, simple, flat minimalist avatar icon (a neutral line-art head-and-shoulders symbol, not a realistic person) with the label "Alex, new joiner".

LAYOUT (top to bottom)
1. Header: title, a story headline in accent blue, then the intro with the small avatar icon.
2. Journey timeline: a thin vertical accent-blue line down the left side with 5 circular day badges (MON, TUE, WED, THU, FRI). Next to each badge is a day card containing:
   - Top row: line icon + AI name (bold) + tagline (grey, small)
   - A user chat bubble (light grey) with Alex's words
   - An AI reply bubble (light blue) with the AI's response
   - An outcome line with a green check mark
   - A small grey stats line
3. A short wrap-up line under the timeline, centred and bold.
4. "THE IMPACT SO FAR": 4 equal stat blocks in a row, each with a big bold navy number and a small grey label.
5. "WHAT'S COMING FOR ALEX NEXT": a compact 5-row list.
6. Footer line, centred, in italic grey.

EXACT TEXT (render exactly as written, nothing added or removed)
Title: "Service Desk AI Initiatives 2026 & Their Impact"
Story headline: "Alex's first week: 5 issues, almost no waiting"
Avatar label: "Alex, new joiner"
Intro: "Meet Alex, who joined us this Monday. Every day brought a new IT issue, and every time AI got Alex sorted fast."

MON: "1C AI Assistant" | "One chat for IT, HR and finance help"
Alex: "I need VS Code."
AI: "Here's the request form. Submit it right here."
Outcome: "Raised in seconds, no portal switching"
Stats: "2,330 users in Phase 1 · 39 Nexthink fix scripts"

TUE: "Genesys AI Helpline" | "Say it once, fixed on the call"
Alex: "I'm locked out."
AI: "OTP sent. Your account is unlocked."
Outcome: "Fixed during the call, made the meeting on time"
Stats: "3 on-call fixes: unlock, password, MFA"

WED: "Engage AI" | "A fix suggested the moment you raise a ticket"
Alex: "I can't hear my teammates on calls."
AI: "Audio driver issue found. Update it in one click."
Outcome: "Back on the call in minutes"
Stats: "13 service offerings · Solution accuracy 22% → 32%"

THU: "Expert Co-Resolve" | "Your engineer has the answer from the start"
Alex: "My Outlook won't sync."
AI: "Engineer, here's the step-by-step resolution plan."
Outcome: "Fixed on the first attempt"
Stats: "7 min faster per ticket · 1,000+ solutions, 75% accurate"

FRI: "Proactive AI" | "Issues fixed before you notice"
Alex: "No ticket. No call. Nothing to report."
AI: "Oversized browser cache found and cleared."
Outcome: "Alex's laptop just runs smoother"
Stats: "~1.4K fewer requests every month"

Wrap-up: "5 issues. 5 channels. Almost no waiting."

Section: "THE IMPACT SO FAR"
"79%" - "endpoint chats resolved by AI"
"187" - "issues you can just say on the helpline"
"111+ TB" - "browser cache cleared"
"~13K" - "fewer manual tickets"

Section: "WHAT'S COMING FOR ALEX NEXT"
"Chat: All-user rollout · ARIYA endpoint insights · Intune & ServiceNow requests"
"Phone: Nexthink scripts from calls · VPN/Zscaler health checks · Voice ticket status"
"Tickets: Nexthink remote actions · Conversational hardware & software requests"
"Engineers: Real-time KB tips · Worklog analysis · AD, Intune & Nexthink"
"Proactive: Crash alerts with driver updates · Teams crash fixes · Office repair"

Footer: "Chat, call or raise a ticket: AI is ready to help you too."

STRICT RULES
- Render every word and number exactly as given, with correct spelling. No extra text, placeholder text, invented numbers, dates, logos, QR codes, watermarks or brand marks.
- No realistic people or faces, no robots, glowing brains, circuit boards, neon, holograms or sci-fi imagery.
- Day badges sit exactly on the timeline line. All day cards have equal width and spacing. Nothing overlaps or is cut off.
```

---

## Fix-up prompts (use in the same chat after generating)

**Fix a typo without changing the design**
```
Keep the image exactly the same: same layout, colours, fonts, spacing and every other word. Only correct this text: "[wrong text]" should read "[correct text]".
```

**Too crowded? Split into two images**
```
The content is too dense for one image. Recreate this design as TWO portrait images (1024 x 1536 each) with identical style, colours and fonts.
Image 1: header + the first three AI sections.
Image 2: the last two AI sections + THE IMPACT SO FAR + COMING NEXT + footer.
Generate Image 1 now. Same text rules apply: render all text exactly as given.
```
Then send: `Now generate Image 2 in exactly the same style.`

**Make it more minimal**
```
Keep all text and the layout the same, but make it more minimal: more whitespace, thinner borders, remove any decorative elements, and use fewer colour accents.
```

**Landscape version (for screens or slides)**
```
Recreate this exact newsletter as a landscape image (1536 x 1024, 3:2) for display screens. Keep all text, colours and fonts identical. Rearrange the sections into columns.
```

---

# Approved master content: alternative layouts

The prompts below use the approved master content word for word (the five 3-sentence AI descriptions, the example strips, the impact cards and the polished Coming next). Run each in a **new chat**.

## PROMPT B: Navy Sidebar Layout

```
Create a professional, minimalist corporate newsletter as a single tall portrait image (1024 x 1536, 2:3). Style: a premium corporate report with a navy sidebar on the left and a wide white main column on the right.

STYLE
- Calm, muted, professional. Flat design, generous whitespace, thin line icons, no heavy shadows.
- Colours (use only these): navy #0B1F3A (sidebar background and headings), muted blue #4A6FA5 (accents, icons, highlighted words), pale blue-grey #F3F6FA (example strips and soft backgrounds), body text grey-navy #3A4556, soft green #2E9E6A (check marks only), white #FFFFFF (main background and sidebar text).
- Typography: one clean sans-serif family (Inter / Helvetica style). Clear hierarchy. Body text at a comfortable reading size with relaxed line spacing, never condensed or squeezed.

LAYOUT
1. HEADER (full width, white): top-left the word "Cognizant" as a simple navy wordmark. Top-right, small grey text "IT Infra Service Desk – CIS  /  December 2026". Below: the large navy title, the subtitle and the intro paragraph. Right of the title, a small flat line illustration of a laptop whose screen shows a headset icon, a small muted-blue rounded badge with white text "AI" and a sparkle, and a soft green check mark. Thin divider line below the header.
2. BODY, split into two columns:
   - LEFT SIDEBAR (about 30% width, navy #0B1F3A, full height of the body):
     • Heading in white: "The impact so far"
     • Four stacked stat blocks separated by thin light lines. Each has a small white line icon, a big bold white number, a short bold white label and a small light grey-blue (#C9D4E5) context line.
     • Then the heading in white: "Coming next"
     • Five short items, each with a small muted label in light blue (#9FB4D6) and white text.
   - MAIN COLUMN (about 70% width, white): the five AI sections stacked vertically, separated by thin light dividers. Each section: a small muted-blue line icon beside the bold navy title; the 3-sentence description below it (a few key phrases in bold muted blue, no labels); then an example strip in a pale blue-grey rounded box (#F3F6FA), in italic, with the user's words in bold quotes, a thin arrow → and the outcome, ending with a small soft green check mark.
3. FOOTER (full width): a thin muted-blue line, then the bold navy closing line on the left.

EXACT TEXT (render exactly as written, nothing added or removed)

Header
Top-right: "IT Infra Service Desk – CIS  /  December 2026"
Title: "Service Desk AI Initiatives 2026 and Their Impact"
Subtitle: "Faster fixes. Fewer steps. Help that fits your issue."
Intro: "In 2026, AI came to every Service Desk channel. Describe your issue in chat, on a call or in a ticket. Some fixes happen before you even ask."

Main column

1C AI Assistant
"Your single chat for IT, HR and finance help, inside OneCognizant (1C). Behind one conversation, a team of specialist AI agents works out what you need and responds: fixing a slow laptop with a remote script, raising software or hardware requests from the catalog, or applying for leave. If a fix doesn't work, it shows a short summary of the right knowledge article, with a link to the full guide."
Example strip: "I need VS Code." → Request raised in seconds, right in the chat ✓

Genesys AI Helpline
"Call the service desk and simply describe your issue in your own words, with no menus to navigate. The AI understands the problem and resolves eligible issues during the call, such as unlocking your account, resetting your password or MFA, or sending you a fix by email while it talks you through the steps. If you need a person, you go straight to the right team, and the keypad menu is still available."
Example strip: "I'm locked out." → Unlocked before the call ends ✓

Engage AI
"As soon as you raise a ticket, Engage AI reads your description and works out what's wrong. It suggests clear self-help steps or a one-click fix, such as updating a driver, so you can resolve the issue yourself straight away. If the issue persists, the ticket moves to an engineer automatically, with nothing lost."
Example strip: "I can't hear my teammates." → One-click audio driver update, back on the call in minutes ✓

Expert Co-Resolve
"An AI co-pilot for every service desk engineer, formerly known as Resolver AI. When your ticket is assigned, it reads the details and recommends a proven, step-by-step resolution plan, drawn from issues we've already solved. Engineers fix complex issues faster and right the first time, without waiting for a lead or specialist."
Example strip: "My Outlook won't sync." → Fixed on the first attempt ✓

Proactive AI
"Your device is checked automatically on a regular schedule, with no action needed from you. It looks for early warning signs such as slow startup, frozen apps, network delays, a large Outlook file or an oversized browser cache. When it finds one, it fixes it in the background before it affects your work."
Example strip: A slow browser, never reported → Cache cleared before it became a problem ✓

Sidebar
Heading: "The impact so far"
[chat icon] "79%" / "Chats resolved by AI" / "Endpoint chats on 1C AI Assistant, 1–10 Dec"
[phone icon] "187" / "Issues you can simply say" / "on the Genesys AI Helpline"
[sparkle icon] "111+ TB" / "Browser cache cleared" / "automatically, in the background"
[ticket icon] "~13K" / "Fewer manual tickets" / "Sep 2025 compared with Aug 2026"

Heading: "Coming next"
Chat: "Available to all users, with ARIYA device insights and Intune, Company Portal and ServiceNow requests in chat"
Phone: "Nexthink fixes started from your call, VPN and Zscaler checks with your consent, and ticket updates by voice"
Tickets: "Remote fixes applied straight from your ticket, plus guided hardware and software requests"
Engineers: "Live knowledge suggestions, full ticket history analysis, and AD, Intune and Nexthink built in"
Device care: "Automatic driver and firmware updates after crashes, plus proactive Teams and Office repairs"

Footer: "Less time fixing, more time doing."

STRICT RULES
- Render every word and number exactly as written, with correct spelling. Do not add, remove or invent any text, numbers, dates, logos, QR codes or watermarks.
- Body text must be the same size in all five AI sections and never condensed. Wrap long lines instead of squeezing them.
- No robots, glowing brains, circuit boards, neon, sci-fi imagery or stock-photo people.
- Perfect alignment, equal spacing between sections, nothing overlapping, cropped or cut off at the edges.
```

## PROMPT D: New Joiner's First Week (Timeline)

```
Create a professional, minimalist corporate newsletter as a single tall portrait image (1024 x 1536, 2:3). Theme: a new joiner's first week, shown as a vertical Monday-to-Friday journey timeline. Each day the new joiner meets a different IT issue and a different service desk AI, and gets fast support.

STYLE
- Calm, muted, professional. Flat design, generous whitespace, thin line icons, no heavy shadows.
- Colours (use only these): navy #0B1F3A (headings), muted blue #4A6FA5 (timeline line, day badges, icons, highlighted words), pale blue-grey #F3F6FA (example strips and soft backgrounds), body text grey-navy #3A4556, soft green #2E9E6A (check marks only), white #FFFFFF (background and cards).
- Typography: one clean sans-serif family (Inter / Helvetica style). Clear hierarchy. Body text at a comfortable reading size with relaxed line spacing, never condensed or squeezed.

LAYOUT (top to bottom)
1. HEADER: top-left the word "Cognizant" as a simple navy wordmark. Top-right, small grey text "IT Infra Service Desk – CIS  /  December 2026". Then the large navy title, a story headline in muted blue, and the intro. Beside the intro, a small, simple, flat line-art avatar symbol (neutral head-and-shoulders outline, not a realistic person) with the small label "Alex, new joiner". Thin divider below.
2. TIMELINE: a thin vertical muted-blue line on the left with five circular muted-blue day badges with white text (MON, TUE, WED, THU, FRI). Next to each badge is a white card with a thin light border and rounded corners, containing: a small muted-blue line icon beside the bold navy AI name; the 3-sentence description (no labels); and the "Alex's moment" strip in a pale blue-grey rounded box (#F3F6FA), in italic, with Alex's words in bold quotes, a thin arrow → and the outcome, ending with a small soft green check mark.
3. WRAP-UP: one centred bold navy line.
4. "The impact so far": four equal white cards on a pale blue-grey band, each with a small muted-blue line icon, a big bold navy number, a short bold label and a small grey context line.
5. "What's coming next": a two-column table with muted-blue labels on the left, text on the right and thin divider lines.
6. FOOTER: a thin muted-blue line, then the bold navy closing line.

EXACT TEXT (render exactly as written, nothing added or removed)

Header
Top-right: "IT Infra Service Desk – CIS  /  December 2026"
Title: "Service Desk AI Initiatives 2026 and Their Impact"
Story headline: "Alex's first week: 5 issues, almost no waiting"
Avatar label: "Alex, new joiner"
Intro: "Meet Alex, who joined us this Monday. Every day brought a new IT issue, and every time AI got Alex sorted fast, across chat, phone, tickets and even before Alex had to ask."

MON · 1C AI Assistant
"Your single chat for IT, HR and finance help, inside OneCognizant (1C). Behind one conversation, a team of specialist AI agents works out what you need and responds: fixing a slow laptop with a remote script, raising software or hardware requests from the catalog, or applying for leave. If a fix doesn't work, it shows a short summary of the right knowledge article, with a link to the full guide."
Alex's moment: "I need VS Code." → Request raised in seconds, right in the chat ✓

TUE · Genesys AI Helpline
"Call the service desk and simply describe your issue in your own words, with no menus to navigate. The AI understands the problem and resolves eligible issues during the call, such as unlocking your account, resetting your password or MFA, or sending you a fix by email while it talks you through the steps. If you need a person, you go straight to the right team, and the keypad menu is still available."
Alex's moment: "I'm locked out." → Unlocked before the call ends, just in time for the team meeting ✓

WED · Engage AI
"As soon as you raise a ticket, Engage AI reads your description and works out what's wrong. It suggests clear self-help steps or a one-click fix, such as updating a driver, so you can resolve the issue yourself straight away. If the issue persists, the ticket moves to an engineer automatically, with nothing lost."
Alex's moment: "I can't hear my teammates." → One-click audio driver update, back on the call in minutes ✓

THU · Expert Co-Resolve
"An AI co-pilot for every service desk engineer, formerly known as Resolver AI. When your ticket is assigned, it reads the details and recommends a proven, step-by-step resolution plan, drawn from issues we've already solved. Engineers fix complex issues faster and right the first time, without waiting for a lead or specialist."
Alex's moment: "My Outlook won't sync." → Fixed on the first attempt ✓

FRI · Proactive AI
"Your device is checked automatically on a regular schedule, with no action needed from you. It looks for early warning signs such as slow startup, frozen apps, network delays, a large Outlook file or an oversized browser cache. When it finds one, it fixes it in the background before it affects your work."
Alex's moment: A slow browser, never reported → Cache cleared before it became a problem ✓

Wrap-up: "5 issues. 5 channels. Almost no waiting."

Heading: "The impact so far"
[chat icon] "79%" / "Chats resolved by AI" / "Endpoint chats on 1C AI Assistant, 1–10 Dec"
[phone icon] "187" / "Issues you can simply say" / "on the Genesys AI Helpline"
[sparkle icon] "111+ TB" / "Browser cache cleared" / "automatically, in the background"
[ticket icon] "~13K" / "Fewer manual tickets" / "Sep 2025 compared with Aug 2026"

Heading: "What's coming next"
Chat: "Available to all users, with ARIYA device insights and Intune, Company Portal and ServiceNow requests in chat"
Phone: "Nexthink fixes started from your call, VPN and Zscaler checks with your consent, and ticket updates by voice"
Tickets: "Remote fixes applied straight from your ticket, plus guided hardware and software requests"
Engineers: "Live knowledge suggestions, full ticket history analysis, and AD, Intune and Nexthink built in"
Device care: "Automatic driver and firmware updates after crashes, plus proactive Teams and Office repairs"

Footer: "Less time fixing, more time doing."

STRICT RULES
- Render every word and number exactly as written, with correct spelling. Do not add, remove or invent any text, numbers, dates, logos, QR codes or watermarks.
- Body text must be the same size in all five day cards and never condensed. Wrap long lines instead of squeezing them.
- No realistic people or faces, no robots, glowing brains, circuit boards, neon or sci-fi imagery.
- Day badges sit exactly on the timeline line. All cards have equal width and spacing. Nothing overlaps, is cropped or cut off at the edges.
```
