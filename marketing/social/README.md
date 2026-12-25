# TalentLoom social (Instagram + TikTok @talentloomhq)

- `content.py`: the 30-day plan (Nov 5 – Dec 4, 2026): 12 picture/carousel posts, 8 Reels, 30 Stories, captions.
- `render.py`: renders the images and Reels (`python3 render.py all`), output in `out/`. Copy finished media to
  `public/social/` so it is served at `https://talentloom.live/social/<file>` for Buffer.
- Buffer org `659c78c3cd8cc3bc4dd734e5` (free plan: 10 scheduled posts per channel at a time).
  Instagram channel `6aeba166e29c69a17163c082`, TikTok channel `6aeba216e29c69a17163c8a4`.
- Goal: followers and sign-ups at talentloom.live/signup.

## Scheduled as of Nov 4
Instagram: p01 (sent Nov 5), r01, p02, p03, r02, p04, r03, p05, r04, p06, r05 (times from content.py).
TikTok (7:00pm CT): p01 Nov 5, r01 Nov 6, r02 Nov 8, p03 Nov 9, r05 Nov 10, r03 Nov 12, p04 Nov 13, r06 Nov 15, r04 Nov 17, r07 Nov 19.
Nov 6: added TikTok p06 carousel Nov 18.
Nov 7: added IG p07 (Nov 21), IG r06 (Nov 24), TikTok r08 (Nov 21).
Nov 9: added IG p08 (Nov 23) and new TikTok Reel r09 (Nov 11, Reel version of p03 with a frame-0 hook). r09 is not yet scheduled on IG. Still unscheduled: IG p08, r07, p09, p10, r08, p11, p12, Stories; TikTok carousels p03, p07–p12.
Nov 10: added TikTok p07 privacy carousel (Nov 22 7pm). TikTok photo posts are NOT dead (m01 photo got 46 views), keep mixing them in.
Nov 11: added IG r09 (Nov 25 6pm), TikTok p08 (Nov 23 7pm).
Nov 12: added IG p09 (Nov 27 10am), TikTok p09 (Nov 27 7pm). r09 frame-0 hook did not improve watch time (0.98s).
Nov 13: added TikTok p10 (Dec 1 7pm).
Nov 14: added IG r07 (Nov 29 6pm), TikTok p11 (Dec 3 7pm).
Nov 15: added IG p10 (Dec 1 11:30am).
Nov 16: added TikTok p12 (Dec 4 7pm). TikTok has now scheduled every item in the 30-day plan.
Nov 17: added IG r08 (Dec 2 6pm). New post-plan carousels m02 (villain: never pay to sign) and p13 (3 numbers managers check) added to content.py, rendered and served; not yet scheduled.
Nov 18-19: IG p11 (Dec 3), TikTok m02 (Dec 6), p13 (Dec 8).
Nov 20: IG p12 (Dec 4). New p14 step-by-step carousel added, scheduled TikTok Dec 10 7pm.
Nov 21: IG p02 (Dec 5 10am). New p15 "A manager just DM'd you" step-by-step carousel added, rendered, served; not yet scheduled.
Nov 25: IG p13 (Dec 8 11:30am).
Nov 26: IG p14 (Dec 10 11:30am). Not yet scheduled: Instagram p15-p18 and all Stories; TikTok p18 (Dec 18 7pm when a slot frees).
Nov 27-28: IG p15 (Dec 12 11:30am), TikTok p18 (Dec 18 7pm). New p19 brand-pitch step carousel added, served, not yet scheduled (TikTok Dec 20 7pm next).
Nov 30-Dec 1: IG p16 (Dec 14 11:30am), IG p17 (Dec 16 11:30am). Not yet scheduled: IG p18, p19, Stories; TikTok p19 (Dec 20 7pm).
Dec 2: TikTok p19 (Dec 20 7pm). New p20 brand-deal "before you sign" carousel added and served.
Dec 3: IG p18 (Dec 18 11:30am), IG p19 (Dec 20 11:30am). Not yet scheduled: IG p20, Stories; TikTok p20 (Dec 22 7pm).
Dec 4: IG p20 (Dec 22 11:30am), TikTok p20 (Dec 22 7pm). New p21 "spot a fake agency" step carousel added and served; not yet scheduled (TikTok Dec 24 7pm next, then IG).
Dec 5: IG p21 (Dec 24 11:30am), TikTok p21 (Dec 24 7pm). New p22 "a brand asked your rate" step carousel added and served; not yet scheduled (Dec 26 next on both).
Dec 6: IG p22 (Dec 26 11:30am). New p23 "a brand went quiet? follow up" step carousel added and served; not yet scheduled. TikTok next: p22 (Dec 26 7pm), then p23 (Dec 28).
Dec 7: TikTok p22 (Dec 26 7pm). New p24 "your brand post is live, now do this" step carousel added and served; not yet scheduled. Next on both: p23 (Dec 28), then p24 (Dec 30).
Dec 8-10: IG p23 (Dec 28), TikTok p23 (Dec 28 7pm), IG p24 (Dec 30 11:30am). New p25, p26, p27 (question-hook "not growing? check these 4") added and served; not yet scheduled.
Dec 11: TikTok p24 (Dec 30 7pm). New p28 "your media kit needs these 4 things" step carousel added and served; not yet scheduled. Next on both: p25 (Jan 1), p26 (Jan 3), p27 (Jan 5), p28 (Jan 7).
Dec 12: IG p25 (Jan 1 11:30am). Not yet scheduled: IG p26-p28, Stories; TikTok p25 (Jan 1 7pm), p26-p28.
Dec 14: IG p26 (Jan 3 11:30am). Not yet scheduled: IG p27-p28, Stories; TikTok p26 (Jan 3 7pm), p27-p28.
Dec 15: TikTok p26 (Jan 3 7pm). Not yet scheduled: IG p27-p28, Stories; TikTok p27-p28 (Jan 5, Jan 7).
Dec 16: IG p27 (Jan 5 11:30am). Not yet scheduled: IG p28, Stories; TikTok p27-p28 (Jan 5, Jan 7 7pm).
Dec 17: TikTok p27 (Jan 5 7pm). New p29 "turn your best post into your next 3" step carousel added and pushed; not yet scheduled. Not yet scheduled: IG p28-p29, Stories; TikTok p28-p29 (Jan 7, Jan 9 7pm).
Dec 18: IG p18 failed at 11:30am (temporary network error), rescheduled to Dec 19 11:30am. Not yet scheduled: IG p28-p29, Stories; TikTok p28-p29 (Jan 7, Jan 9 7pm).
Dec 19: TikTok p18 failed Dec 18 (TikTok photo-post outage), left unscheduled. New Reel r10 (video version of p18): TikTok Dec 21 7pm, IG Dec 23 6pm. Not yet scheduled: p28-p29 on both (Jan 7, Jan 9), Stories.
Dec 22: New Reels r13 (video of p22) and r14 (video of p29). TikTok p22 slot (Dec 26 7pm) now uses r13; TikTok r14 (Jan 9 7pm); IG p29 (Jan 9 11:30am). Not yet scheduled: Stories.
Dec 23: New Reels r15 (video of p23) and r16 (video of p19). TikTok p23 slot (Dec 28 7pm) now uses r15; TikTok r16 (Jan 11 7pm). Not yet scheduled: Stories; IG versions of r11-r16.
Dec 24: New Reel r17 (video of p24); TikTok p24 slot (Dec 30 7pm) now uses r17. IG Stories started: story-2026-11-05 (Dec 25 9am, signup link), story-2026-11-06 (Dec 27 9am). Skip date-bound Stories (11-09, 11-15, 11-16, 11-17, 11-26, 11-30, 12-04).

Dec 25: New Reels r18 (video of p25) and r19 (video of p14). TikTok p25 slot (Jan 1 7pm) now uses r18; TikTok r19 (Jan 13 7pm). IG story-2026-11-07 (Dec 29 9am).

## Daily log
See LOG.md.

## Product demos (added Nov 6)
`d01.mp4` (creator demo) and `d02.mp4` (company demo) are being posted BY HAND by the owner with trending audio.
Do NOT schedule d01 or d02 in Buffer on any channel.

## Brand line and villains (owner direction, Nov 6) — use in captions and new content
- Line: "You don't need a million followers to get a manager. You need the right people to see your real numbers."
- Villains: gatekeeping (managers only look at the biggest accounts) and fake "agencies" that charge creators to sign.
- m01 = manifesto carousel (replaces p02 on Nov 7; p02 moved to Dec 5).
- spotlight.py = weekly Founding Creator Spotlight carousel (Fridays). Only with the creator's written OK.
- The owner films her own founder videos; she'll send them to be scheduled.
