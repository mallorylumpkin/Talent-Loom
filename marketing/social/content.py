# TalentLoom Instagram: 30 days (Nov 5 – Dec 4, 2026). Times are America/Chicago.
BRAND_LINE = "You don't need a million followers to get a manager. You need the right people to see your real numbers."
# Villains: gatekeeping (managers only look at huge accounts) and fake agencies that charge creators upfront fees.
# Slide markup: *word* = violet highlight, _word_ = coral highlight, | = line break.

TAGS_CREATOR = "#contentcreator #creatortips #smallcreator #influencertips #creatoreconomy"
TAGS_MANAGER = "#talentmanagement #influencermarketing #creatoreconomy #talentmanager"
LINK = "talentloom.live"

FEED = [
  # ---------------- Week 1: founding creators ----------------
  dict(id="p01", date="2026-11-05", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Meet TalentLoom", title="Where growing creators get *found*"),
    dict(t="statement", title="Managers are looking for creators.|Most can't find the _right_ ones."),
    dict(t="step", n="1", title="Build a free talent profile", body="Bio, niche, portfolio and media kit in one professional page."),
    dict(t="step", n="2", title="Connect your accounts", body="Instagram, TikTok, YouTube or Facebook. Your follower and engagement stats fill in on their own."),
    dict(t="step", n="3", title="Get found by vetted managers", body="Every company is reviewed before it can search. You choose what each one sees."),
    dict(t="cta", title="Free for creators 18+", body="Link in bio"),
  ], caption=(
    "Growing fast but still no manager? That's the gap we built TalentLoom for.\n\n"
    "Make one free profile, connect your accounts, and vetted management companies can find you "
    "with numbers they don't have to double-check.\n\n"
    "Founding Creator spots are open now. Link in bio.\n\n" + TAGS_CREATOR)),

  dict(id="r01", date="2026-11-06", time="18:00", kind="reel", scenes=[
    dict(lines=["How do talent managers", "*actually* find creators?"], d=2.6),
    dict(lines=["Not by luck."], d=1.6, dark=True),
    dict(lines=["1. Referrals from", "creators they manage"], d=2.2),
    dict(lines=["2. Scrolling niche", "hashtags and sounds"], d=2.2),
    dict(lines=["3. Checking your", "_numbers_ before they DM"], d=2.4),
    dict(lines=["Make step 3 easy.", "Show *verified* stats."], d=2.6),
    dict(lines=["Free profile at", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "Managers check your numbers before they ever reach out. Screenshots get edited and media kits go stale, "
    "so a lot of good creators get skipped.\n\n"
    "On TalentLoom your stats come straight from Instagram, TikTok, YouTube or Facebook.\n\n"
    "Save this if you're hoping to get signed this year.\n\n" + TAGS_CREATOR)),

  dict(id="m01", date="2026-11-07", time="10:00", kind="carousel", slides=[
    dict(t="cover", kicker="Small creators, read this", title="You don't need a *million followers* to get a manager."),
    dict(t="statement", title="You need the right people to see your _real numbers._"),
    dict(t="list", n="01", title="Gatekeeping", body="Managers only look at the biggest accounts, so great creators at 10K never get seen."),
    dict(t="list", n="02", title="Fake \u201cagencies\u201d", body="They charge small creators a fee to sign, then disappear."),
    dict(t="statement", title="So we built TalentLoom.|Vetted managers search creators by their *real numbers*. Free for creators."),
    dict(t="cta", title="Get seen by the right people", body="Link in bio"),
  ], caption=(
    "You don't need a million followers to get a manager. You need the right people to see your real numbers.\n\n"
    "Two things keep growing creators stuck: managers who only look at the biggest accounts, and fake agencies "
    "that charge you to sign. TalentLoom is built to fix both.\n\n"
    "Every company is vetted, your stats come straight from your accounts, and it's free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),

  dict(id="p02", date="2026-12-05", time="10:00", kind="image", slides=[
    dict(t="quote", title="Your numbers deserve to be *believed.*"),
  ], caption=(
    "Connect your accounts once and your follower count, average views and engagement rate update on their own. "
    "Each stat is labeled with where it came from, so managers know it's real.\n\n"
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),

  dict(id="p03", date="2026-11-09", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="5 signs you're ready for a *manager*"),
    dict(t="list", n="01", title="Brands are emailing you", body="And you're spending hours on rates, contracts and follow-ups."),
    dict(t="list", n="02", title="You post on a schedule", body="Managers look for consistency more than one viral video."),
    dict(t="list", n="03", title="Your niche is clear", body="People know what you're about within 3 posts."),
    dict(t="list", n="04", title="Your engagement holds up", body="Comments and saves keep pace as you grow."),
    dict(t="list", n="05", title="You'd rather create than negotiate", body="That's the job a good manager takes off your plate."),
    dict(t="cta", title="3 out of 5? Make your profile.", body="Free at talentloom.live"),
  ], caption=(
    "How many of these are you? Tell us in the comments.\n\n"
    "If it's 3 or more, it might be time to get in front of management teams. "
    "TalentLoom is free for creators. Link in bio.\n\n" + TAGS_CREATOR)),

  dict(id="r02", date="2026-11-10", time="18:00", kind="reel", scenes=[
    dict(lines=["Red flags from a", "_fake_ management agency"], d=2.6),
    dict(lines=["🚩 They charge you", "an upfront fee"], d=2.2, dark=True),
    dict(lines=["🚩 \"Sign today or", "lose the spot\""], d=2.2, dark=True),
    dict(lines=["🚩 No contract you", "can read first"], d=2.2, dark=True),
    dict(lines=["🚩 They won't name", "a single client"], d=2.2, dark=True),
    dict(lines=["Real managers earn", "when *you* earn."], d=2.4),
    dict(lines=["Vetted companies only.", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "Send this to a creator friend who just got a \"management offer\" in their DMs.\n\n"
    "A real manager is paid from the deals they help you land. If someone asks you to pay first, walk away.\n\n"
    "Every company on TalentLoom is reviewed before it can search for creators, and none are allowed "
    "to charge creators upfront fees.\n\n" + TAGS_CREATOR + " #influencerscam")),

  dict(id="p04", date="2026-11-12", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Creator tips", title="What managers look at *first*"),
    dict(t="list", n="01", title="Real engagement", body="Likes, comments and views compared to your follower count."),
    dict(t="list", n="02", title="A clear niche", body="Brands buy audiences. Managers sell them."),
    dict(t="list", n="03", title="Consistency", body="A steady posting rhythm over the last 90 days."),
    dict(t="list", n="04", title="How you present yourself", body="A bio, a media kit and a way to reach you."),
    dict(t="card", title="TalentLoom puts all four on *one page*"),
    dict(t="cta", title="Build your free profile", body="Link in bio"),
  ], caption=(
    "Managers make a call on your profile in about the time it takes to scroll it. Make those seconds count.\n\n"
    "Save this for your next profile refresh.\n\n" + TAGS_CREATOR)),

  dict(id="r03", date="2026-11-13", time="18:00", kind="reel", scenes=[
    dict(lines=["Your talent profile", "in *60 seconds*"], d=2.4),
    dict(lines=["Step 1", "Add your bio and niche"], d=2.2, step=True),
    dict(lines=["Step 2", "Connect Instagram or TikTok"], d=2.2, step=True),
    dict(lines=["Your stats", "fill in on their own"], d=2.4, statcard=True),
    dict(lines=["Step 3", "Choose who sees what"], d=2.2, step=True),
    dict(lines=["Step 4", "Turn on discovery"], d=2.2, step=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "Four steps and you're in front of management teams. Your profile stays hidden until you turn on discovery.\n\n"
    "Link in bio to make yours.\n\n" + TAGS_CREATOR)),

  dict(id="p05", date="2026-11-15", time="10:00", kind="image", slides=[
    dict(t="countdown", kicker="Tuesday, Nov 17", title="TalentLoom goes *public*"),
  ], caption=(
    "Two days. Founding Creators who join before launch get featured placement when we open to every "
    "management company.\n\nLink in bio.\n\n" + TAGS_CREATOR)),

  # ---------------- Week 3: launch ----------------
  dict(id="r04", date="2026-11-17", time="11:00", kind="reel", scenes=[
    dict(lines=["TalentLoom is", "*live.*"], d=2.0, dark=True),
    dict(lines=["For creators who are", "growing fast"], d=2.0),
    dict(lines=["and still don't", "have a _manager_"], d=2.0),
    dict(lines=["One free profile.", "Verified stats."], d=2.2, statcard=True),
    dict(lines=["Vetted management", "companies searching."], d=2.2),
    dict(lines=["You decide", "who sees what."], d=2.0),
    dict(lines=["Get found.", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "We're live.\n\n"
    "TalentLoom is a network where growing creators get found by vetted talent management companies, "
    "with stats pulled straight from their accounts.\n\n"
    "Free for creators 18+. Link in bio. Tag a creator who should be on here.\n\n" + TAGS_CREATOR)),

  dict(id="p06", date="2026-11-18", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="How it works", title="From profile to *inquiry*"),
    dict(t="step", n="1", title="You build a free profile", body="Takes about 10 minutes."),
    dict(t="step", n="2", title="Your stats sync daily", body="From Instagram, TikTok, YouTube and Facebook. LTK, ShopMy and Amazon too."),
    dict(t="step", n="3", title="Managers search by niche", body="Platform, audience size and engagement."),
    dict(t="step", n="4", title="They send an inquiry", body="You read it and decide. No pressure, no fees."),
    dict(t="cta", title="Ready when you are", body="Link in bio"),
  ], caption=(
    "Here's exactly what happens after you sign up. Questions? Drop them below and we'll answer every one.\n\n"
    + TAGS_CREATOR)),

  dict(id="r05", date="2026-11-19", time="18:00", kind="reel", scenes=[
    dict(lines=["Engagement rate,", "*explained*"], d=2.2),
    dict(lines=["(likes + comments)", "÷ followers × 100"], d=2.6, dark=True),
    dict(lines=["10,000 followers", "400 likes + comments"], d=2.4),
    dict(lines=["= _4%_", "engagement rate"], d=2.2),
    dict(lines=["Managers compare it", "across your niche"], d=2.4),
    dict(lines=["TalentLoom works it out", "for you, every day"], d=2.4, statcard=True),
    dict(lines=["Free profile at", "talentloom.live"], d=2.4, end=True),
  ], caption=(
    "The one number managers check before your follower count.\n\n"
    "Average likes plus comments on your recent posts, divided by your followers. "
    "Connect your account on TalentLoom and it's calculated for you.\n\n"
    "Save this so you don't have to do the math again.\n\n" + TAGS_CREATOR)),

  dict(id="p07", date="2026-11-21", time="10:00", kind="carousel", slides=[
    dict(t="cover", kicker="Your profile, your rules", title="You decide who sees *what*"),
    dict(t="privacy"),
    dict(t="statement", title="Hidden until you turn on *discovery.*|Disconnect anytime."),
  ], caption=(
    "Every field on your TalentLoom profile can be public, visible only to approved companies, or private. "
    "Companies can't find you until you say so.\n\n" + TAGS_CREATOR)),

  dict(id="p08", date="2026-11-23", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Creator 101", title="Manager vs agent vs *MCN*"),
    dict(t="list", n="M", title="Talent manager", body="Guides your career day to day: brand deals, strategy, growth."),
    dict(t="list", n="A", title="Talent agent", body="Focuses on booking and negotiating specific deals."),
    dict(t="list", n="N", title="MCN / network", body="Groups many creators for platform and brand programs."),
    dict(t="statement", title="Read every contract. Ask what they *take* and for how long."),
    dict(t="cta", title="Find the right fit", body="talentloom.live"),
  ], caption=(
    "These get mixed up all the time, and the difference matters when you sign. "
    "Roles overlap and vary by company, so always ask what someone will actually do for you.\n\n"
    "Share this with a creator who's weighing an offer.\n\n" + TAGS_CREATOR)),

  dict(id="r06", date="2026-11-24", time="18:00", kind="reel", scenes=[
    dict(lines=["Ask these before", "you sign with a *manager*"], d=2.6),
    dict(lines=["\"Who else do", "you represent?\""], d=2.2, dark=True),
    dict(lines=["\"What's your", "commission?\""], d=2.0, dark=True),
    dict(lines=["\"How long is", "the contract?\""], d=2.0, dark=True),
    dict(lines=["\"How do I", "get out of it?\""], d=2.0, dark=True),
    dict(lines=["Good managers", "_answer_ all four."], d=2.4),
    dict(lines=["Meet vetted managers", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "Screenshot these before your next call. A manager who dodges any of them isn't the one.\n\n"
    "Get everything in writing, and have someone you trust read the contract.\n\n" + TAGS_CREATOR)),

  dict(id="p09", date="2026-11-27", time="10:00", kind="carousel", slides=[
    dict(t="cover", kicker="Brand deal season", title="Your media kit *checklist*"),
    dict(t="check", items=["Who you are in one line", "Audience: age, location, gender", "Followers and engagement rate",
                           "Average views per post", "3 best past collabs", "Your rates (or \"rates on request\")", "How to reach you"]),
    dict(t="statement", title="TalentLoom builds it from your *live* stats."),
    dict(t="cta", title="Make yours free", body="Link in bio"),
  ], caption=(
    "Q4 is when brands spend. Is your media kit ready?\n\n"
    "Save this checklist, and if you want one that updates itself, TalentLoom builds it from your connected accounts.\n\n"
    + TAGS_CREATOR + " #mediakit")),

  dict(id="r07", date="2026-11-29", time="18:00", kind="reel", scenes=[
    dict(lines=["POV: a manager", "opens your profile"], d=2.4),
    dict(lines=["They see your", "_real_ numbers"], d=2.6, statcard=True),
    dict(lines=["Your best work,", "front and center"], d=2.2),
    dict(lines=["A clear niche", "and a way to reach you"], d=2.2),
    dict(lines=["They hit", "*Send inquiry*"], d=2.2, dark=True),
    dict(lines=["Be ready for it.", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "This is the moment you're building toward. Make your profile one a manager can say yes to in 10 seconds.\n\n"
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),

  # Added Nov 9: Reel version of p03. TikTok photo posts get ~0 views while Reels get 30-80, and Reel viewers
  # leave at ~1.5-2s, so the hook is visible on frame 0 (instant=True) and the first scene is short.
  dict(id="r09", date="2026-11-11", time="18:00", kind="reel", scenes=[
    dict(lines=["5 signs you're ready", "for a *manager*"], d=1.8, instant=True),
    dict(lines=["01", "Brands are _emailing_ you"], d=1.9, step=True),
    dict(lines=["02", "You post on a schedule"], d=1.8, step=True),
    dict(lines=["03", "Your niche is clear"], d=1.7, step=True),
    dict(lines=["04", "Your engagement holds up"], d=1.8, step=True),
    dict(lines=["05", "You'd rather create than *negotiate*"], d=2.0, step=True),
    dict(lines=["3 out of 5?", "Get in front of managers."], d=2.2, dark=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "How many of these are you? Drop your number in the comments.\n\n"
    "If it's 3 or more, it might be time to get in front of management teams. "
    "TalentLoom is free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),

  # ---------------- Week 5 ----------------
  dict(id="p10", date="2026-12-01", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="For talent managers", title="Scout with *real* numbers", dark=True),
    dict(t="list", n="01", title="Search by niche and platform", body="Filter by audience size and engagement."),
    dict(t="list", n="02", title="Stats from the source", body="Pulled from creators' connected accounts and labeled."),
    dict(t="list", n="03", title="Pipeline and roster", body="Shortlists, notes and team assignments in one place."),
    dict(t="list", n="04", title="Reach out in the app", body="Inquiries and messages creators actually read."),
    dict(t="cta", title="Request access", body="talentloom.live/for-companies"),
  ], caption=(
    "Talent managers: stop chasing screenshots. TalentLoom shows creator stats pulled from the platforms themselves, "
    "with search, pipeline and roster tools built in.\n\n"
    "Plans from $49/month with a 14-day free trial. Companies join by application at talentloom.live/for-companies.\n\n"
    + TAGS_MANAGER)),

  dict(id="r08", date="2026-12-02", time="18:00", kind="reel", scenes=[
    dict(lines=["How do managers", "get *paid?*"], d=2.4),
    dict(lines=["Usually a commission", "on deals they bring in"], d=2.6),
    dict(lines=["Often around", "_10–20%_"], d=2.2, dark=True),
    dict(lines=["Not an upfront fee.", "Ever."], d=2.2, dark=True),
    dict(lines=["Get the %, the length", "and the exit in writing"], d=2.6),
    dict(lines=["Vetted managers only", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "Commission varies by manager and by deal, so always ask and get it in the contract. "
    "What never varies: a legit manager doesn't charge you to sign.\n\n"
    "Follow for more creator business basics.\n\n" + TAGS_CREATOR)),

  dict(id="p11", date="2026-12-03", time="11:30", kind="image", slides=[
    dict(t="platforms", title="All your platforms. *One* profile."),
  ], caption=(
    "Instagram, TikTok, YouTube and Facebook connect for verified stats. Add Amazon Storefront, LTK and ShopMy too.\n\n"
    "One link for managers to see everything. Link in bio.\n\n" + TAGS_CREATOR + " #ltkcreator #shopmycreator")),

  dict(id="p12", date="2026-12-04", time="10:00", kind="carousel", slides=[
    dict(t="cover", kicker="Save for December", title="30-day creator *growth* checklist"),
    dict(t="check", items=["Post on a set schedule (and keep it)", "Reply to every comment in the first hour",
                           "Pin your 3 best posts", "Update your bio with your niche", "Refresh your media kit",
                           "Pitch 5 brands you already use", "Make your TalentLoom profile"]),
    dict(t="cta", title="Start with the last one", body="Link in bio"),
  ], caption=(
    "End the year with momentum. Save this and tick one off every few days.\n\n"
    "Which one are you starting with? Tell us below.\n\n" + TAGS_CREATOR)),

  # ---------------- Added Nov 17: post-plan carousels (Dec 6+) ----------------
  # On TikTok, photo carousels (p04 114 views, m01 59 views with the best watch time) match or beat
  # text-card Reels, and "villain" + "what managers look for" are the two strongest topics.
  dict(id="m02", date="2026-12-06", time="10:00", kind="carousel", slides=[
    dict(t="cover", kicker="Creators, read this", title="A real manager never charges you to *sign.*"),
    dict(t="statement", title="If they want money _before_ any deals,|it isn't management."),
    dict(t="list", n="01", title="The upfront fee", body="“Pay to join our roster.” Real managers earn a commission on deals they help you land."),
    dict(t="list", n="02", title="The rush", body="“Sign today or lose the spot.” A good offer survives a night of reading the contract."),
    dict(t="list", n="03", title="The mystery roster", body="They can't name a single creator they manage."),
    dict(t="statement", title="On TalentLoom every company is *vetted* before it can search.|None can charge creators upfront fees."),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "You don't need a million followers to get a manager. You need the right people to see your real numbers, "
    "and you should never have to pay them to look.\n\n"
    "Send this to a creator who just got a \"management offer\" in their DMs.\n\n"
    "Every company on TalentLoom is reviewed before it can search for creators, and none are allowed to charge "
    "creators upfront fees. Link in bio.\n\n" + TAGS_CREATOR + " #influencerscam")),

  dict(id="p13", date="2026-12-08", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="3 numbers managers check *before* they DM you"),
    dict(t="list", n="01", title="Engagement rate", body="(likes + comments) ÷ followers × 100, compared across your niche."),
    dict(t="list", n="02", title="Average views", body="What a brand can expect from a typical post, not your one viral hit."),
    dict(t="list", n="03", title="Consistency", body="A steady posting rhythm over the last 90 days."),
    dict(t="card", title="Your followers, average views and engagement rate, *from your accounts*"),
    dict(t="cta", title="Build your free profile", body="talentloom.live"),
  ], caption=(
    "Before a manager reaches out, they've already looked at these three. Do you know yours?\n\n"
    "Connect your accounts on TalentLoom and your follower count, average views and engagement rate update on their own, "
    "each labeled with where it came from.\n\n"
    "Save this for your next profile refresh. Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),

  # ---------------- Added Nov 20: step-by-step format ----------------
  # TikTok p06 "how it works" (numbered steps) held attention far longer than anything else
  # (79 views, 11.8s avg watch vs 1-3s), so this reuses the step layout.
  dict(id="p14", date="2026-12-10", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="How to get *found* by a manager in 4 steps"),
    dict(t="step", n="1", title="Say your niche in line one", body="Of your bio. Managers search by niche first."),
    dict(t="step", n="2", title="Pin your 3 best posts", body="So the first thing they see is your strongest work."),
    dict(t="step", n="3", title="Know your numbers", body="Engagement rate and average views, not just followers."),
    dict(t="step", n="4", title="Be where they search", body="Make a free TalentLoom profile and turn on discovery when you're ready."),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "Getting found isn't luck. It's making the first 10 seconds of your profile easy to say yes to.\n\n"
    "Which step are you on? Tell us below.\n\n"
    "Your TalentLoom profile stays hidden until you turn on discovery, and every company is vetted before it can search. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),

  # ---------------- Added Nov 21: step-by-step x anti-scam ----------------
  # Combines the two best TikTok signals: numbered steps (p06, 11.8s avg watch) and the
  # "before you sign" angle (m01, r06).
  dict(id="p15", date="2026-12-12", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="A manager just DM'd you. *Do this* before you reply."),
    dict(t="step", n="1", title="Look them up", body="Find their company and a creator they actually manage."),
    dict(t="step", n="2", title="Ask how they get paid", body="Real managers earn commission on deals. Never an upfront fee."),
    dict(t="step", n="3", title="Get it in writing", body="Commission, contract length and how you can leave."),
    dict(t="step", n="4", title="Take a night", body="A good offer survives you reading the contract."),
    dict(t="card", title="On TalentLoom every company is *vetted* before it can search"),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "Getting a management DM is exciting. Here's how to check it's real before you say yes.\n\n"
    "Send this to a creator who just got one.\n\n"
    "Every company on TalentLoom is reviewed before it can search for creators, and none can charge creators upfront fees. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),

  # ---------------- Added Nov 22: step layout x "before you sign" ----------------
  # Same two signals as p15. Planned as the next TikTok slot after p15 (Dec 14).
  dict(id="p16", date="2026-12-14", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="Got a management contract? *Find these 4 lines* first."),
    dict(t="step", n="1", title="The commission", body="What percent, and on which deals. Only the ones they help with?"),
    dict(t="step", n="2", title="The term", body="How long you're signed for, and whether it renews on its own."),
    dict(t="step", n="3", title="The way out", body="How you can leave, with how much notice, and what you owe after."),
    dict(t="step", n="4", title="The job", body="What they'll actually do for you, written down. Not just promised."),
    dict(t="card", title="Can't find one? *Ask* before you sign."),
    dict(t="cta", title="Vetted managers, free for creators 18+", body="talentloom.live"),
  ], caption=(
    "A contract you can't explain back is a contract you shouldn't sign yet.\n\n"
    "Save this for your next offer, and have someone you trust read the full contract too.\n\n"
    "Every company on TalentLoom is vetted before it can search for creators. Free for creators 18+. Link in bio.\n\n"
    + TAGS_CREATOR)),

  # ---------------- Added Nov 23: step layout x "what managers look at" ----------------
  # p04 ("what managers look at first") is still the most-viewed TikTok post; numbered steps
  # hold attention best (p06). Planned for TikTok Dec 16.
  dict(id="p17", date="2026-12-16", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="Fix your bio so a manager gets it in *5 seconds*"),
    dict(t="step", n="1", title="Line one: your niche", body="What you make and who it's for. Managers search by niche first."),
    dict(t="step", n="2", title="Line two: one proof point", body="A number or a collab you can back up. Not a list of everything."),
    dict(t="step", n="3", title="Line three: how to reach you", body="A business email. Make it easy to say hi."),
    dict(t="step", n="4", title="Then link your proof", body="One link where your real stats live."),
    dict(t="card", title="TalentLoom shows your stats *from your connected accounts*"),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "Your bio is the first thing a manager reads, and most people decide in seconds.\n\n"
    "Save this, then rewrite yours tonight. Drop your niche below and we'll tell you if line one is clear.\n\n"
    "Connect your accounts on TalentLoom and your follower count, average views and engagement rate update on their own. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  dict(id="p18", date="2026-12-18", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="Work out your engagement rate in *4 steps*"),
    dict(t="step", n="1", title="Pick your last 10 posts", body="Recent posts show where you are now, not where you were."),
    dict(t="step", n="2", title="Add likes + comments", body="Do it for each post on its own."),
    dict(t="step", n="3", title="Divide by your followers", body="Each post's total, divided by your follower count."),
    dict(t="step", n="4", title="Times 100, then average", body="That's your engagement rate. Compare it across your niche."),
    dict(t="card", title="Connect your accounts and TalentLoom *calculates it for you*"),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "Managers look at engagement before follower count, so know yours.\n\n"
    "Save this and do the math tonight. Drop your number below if you want a gut check.\n\n"
    "Or connect your accounts on TalentLoom and your engagement rate updates on its own. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),

  # ---------------- Added Nov 28: step layout x brand deals ----------------
  # p09 (media kit checklist) reached 94 TikTok views with 2.0s avg watch, above recent posts;
  # numbered steps still hold attention best. Planned for TikTok Dec 20.
  dict(id="p19", date="2026-12-20", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="Pitch a brand you *already use* in 4 steps"),
    dict(t="step", n="1", title="List 5 brands you buy", body="Things already in your videos. Your content proves the fit."),
    dict(t="step", n="2", title="Find the right person", body="Look for a partnerships or influencer contact, not the support inbox."),
    dict(t="step", n="3", title="Keep it to 4 lines", body="Who you are, why them, one idea, your numbers."),
    dict(t="step", n="4", title="Attach your media kit", body="Real stats, up to date. Then follow up once."),
    dict(t="card", title="TalentLoom builds your media kit *from your live stats*"),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "The easiest first pitch is a brand you already love on camera.\n\n"
    "Save this for your next pitch. Drop a brand you'd love to work with below.\n\n"
    "TalentLoom builds your media kit from your connected accounts, so your numbers are always current. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),

  # ---------------- Added Dec 2: "before you sign" x brand deals ----------------
  # TikTok leaders are step carousels (p04, p06) and the media-kit carousel (p09).
  # This combines the "check before you sign" angle with brand deals. Planned for TikTok Dec 22.
  dict(id="p20", date="2026-12-22", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Before you sign", title="4 things to check in *any brand deal*"),
    dict(t="step", n="1", title="Deliverables", body="How many posts, which platforms, and how many rounds of edits."),
    dict(t="step", n="2", title="Usage rights", body="Can they run your video as an ad? For how long? That's worth more."),
    dict(t="step", n="3", title="Exclusivity", body="Are you blocked from working with competitors, and for how long?"),
    dict(t="step", n="4", title="Payment terms", body="How much, when, and what happens if they pay late. In writing."),
    dict(t="card", title="Send brands a media kit *built from your live stats*"),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "A brand deal email is exciting. Read the terms before you say yes.\n\n"
    "Save this for your next offer, and send it to a creator friend who just got one.\n\n"
    "TalentLoom builds your media kit from your connected accounts, so brands see current numbers. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  # ---------------- Added Dec 4: step layout x villain (fake agencies) ----------------
  # Step carousels (p04, p06, p09) and the anti-scam/"before you sign" angle (m01, r06) carry TikTok.
  # Manager-facing posts (p08, p10) are weakest, so this stays creator-facing. Planned for TikTok Dec 24.
  dict(id="p21", date="2026-12-24", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="Spot a *fake agency* in 4 checks"),
    dict(t="step", n="1", title="They charge you to join", body="Sign-up fees, \"training\" fees, paid portfolios. A legit manager doesn't charge you to sign."),
    dict(t="step", n="2", title="They guarantee results", body="Guaranteed deals or follower growth. Nobody can promise that."),
    dict(t="step", n="3", title="You can't check their work", body="No real roster, no creators you can message and ask."),
    dict(t="step", n="4", title="They rush you", body="\"Sign today or lose the spot.\" Real offers give you time to read."),
    dict(t="card", title="Every company on TalentLoom is *vetted* before it can search for creators"),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "If an \"agency\" DMs you, run these 4 checks before you reply.\n\n"
    "Save this and send it to a creator friend who just got a DM like that.\n\n"
    "Every company on TalentLoom is vetted before it can search for creators. Free for creators 18+. Link in bio.\n\n"
    + TAGS_CREATOR)),
  # ---------------- Added Dec 5: step layout x brand deals (pricing) ----------------
  # Brand-deal step carousels (p09 media kit) and simple creator-facing product posts (p11) reach on TikTok.
  # Creator-facing, no rate numbers or stats invented. Planned for TikTok Dec 26.
  dict(id="p22", date="2026-12-26", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="A brand asked *your rate*. Do this first."),
    dict(t="step", n="1", title="Ask for the brief", body="Deliverables, platforms, timeline. You can't price what you haven't seen."),
    dict(t="step", n="2", title="Know your averages", body="Average views on your last 10 posts. That's what they're really buying."),
    dict(t="step", n="3", title="Price the extras", body="Usage rights and exclusivity are separate line items. Ask about both."),
    dict(t="step", n="4", title="Send it with proof", body="Quote plus a media kit with current numbers, in one reply."),
    dict(t="card", title="TalentLoom builds your media kit *from your connected accounts*"),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "\"What's your rate?\" is the scariest DM a small creator gets. Do these 4 things before you answer.\n\n"
    "Save this for the next one, and send it to a creator friend who's about to quote a brand.\n\n"
    "TalentLoom builds your media kit from your connected accounts, so brands see current numbers. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  # ---------------- Added Dec 6: step layout x brand deals (follow-up) ----------------
  # Creator-facing checklist/step carousels (p09, p11, p12) keep clearing ~90-110 TikTok views on day one.
  # Practical brand-deal how-to, no invented stats. Planned for TikTok Dec 28, IG Dec 28.
  dict(id="p23", date="2026-12-28", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="A brand *went quiet*? Follow up in 4 steps."),
    dict(t="step", n="1", title="Wait a few business days", body="People are busy. One quiet week isn't a no."),
    dict(t="step", n="2", title="Reply in the same thread", body="Keep the context. Don't make them search for your last email."),
    dict(t="step", n="3", title="Add something new", body="A recent post that fits their product, or your updated numbers."),
    dict(t="step", n="4", title="Give an easy yes", body="One clear question: \"Want me to send a quote for one video?\""),
    dict(t="card", title="Send brands a media kit *built from your live stats*"),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "A quiet inbox isn't always a no. Sometimes the pitch just needs one good follow-up.\n\n"
    "Save this for the next pitch that goes quiet, and send it to a creator friend who's waiting on a reply.\n\n"
    "TalentLoom builds your media kit from your connected accounts, so brands see current numbers. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  # ---------------- Added Dec 7: step layout x brand deals (after the post) ----------------
  # Creator-facing brand-deal step carousels keep the TikTok baseline; completes the pitch -> rate -> follow-up arc.
  # No invented stats. Planned for TikTok Dec 30, IG Dec 30.
  dict(id="p24", date="2026-12-30", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="Your brand post is live. *Now do this.*"),
    dict(t="step", n="1", title="Send the results", body="Views, likes, comments, saves, a week after posting. Screenshots, no chasing."),
    dict(t="step", n="2", title="Say what worked", body="One line on which part your audience reacted to most."),
    dict(t="step", n="3", title="Ask about next time", body="\"Any campaigns coming up I'd fit?\" One deal can lead to the next."),
    dict(t="step", n="4", title="Add it to your kit", body="Logo, deliverable, results. Your next pitch gets easier."),
    dict(t="card", title="Your TalentLoom stats *update on their own*"),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "The deal isn't over when the post goes live. These 4 steps are how one brand deal turns into the next one.\n\n"
    "Save this for after your next sponsored post, and send it to a creator friend who just landed one.\n\n"
    "Connect your accounts once and your TalentLoom stats update on their own, so your media kit is always current. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  # ---------------- Added Dec 8: step layout x new-year setup ----------------
  # TikTok: creator-facing step/checklist posts (p09, p11, p12) hold ~90-110 day-one views; scam-warning m02 stalled at 5.
  # Practical, no invented stats. Planned for TikTok Jan 1, IG Jan 1.
  dict(id="p25", date="2027-01-01", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="Set up your *creator year* in 4 steps."),
    dict(t="step", n="1", title="Write down your starting numbers", body="Followers, average views on your last 10 posts, engagement rate. Your baseline."),
    dict(t="step", n="2", title="Say your niche in one line", body="Put it first in your bio so a stranger gets it in 5 seconds."),
    dict(t="step", n="3", title="Pick a rhythm you can keep", body="Three posts a week you hit beats daily posts you drop by February."),
    dict(t="step", n="4", title="List 5 brands you already use", body="Those are your first pitches. Your content already proves the fit."),
    dict(t="card", title="Make your profile so managers *can find you*"),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "New year, clean start. Do these 4 things this week and the rest of the year gets easier.\n\n"
    "Save this, and send it to a creator friend who's making 2027 their year.\n\n"
    "Connect your accounts on TalentLoom and your follower count, average views and engagement rate update on their own. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  # ---------------- Added Dec 9: step layout x manager said no ----------------
  # TikTok p13 ("3 numbers managers check... Do you know yours?") got the best avg watch yet (2.89s, n=1).
  # Creator-facing, no invented stats. Planned for TikTok Jan 3, IG Jan 3.
  dict(id="p26", date="2027-01-03", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="A manager *said no*. Do this next."),
    dict(t="step", n="1", title="Ask one question", body="\"What would you want to see from me in 6 months?\" Then thank them."),
    dict(t="step", n="2", title="Keep your rhythm", body="Don't stop posting to rethink everything. Consistency is part of the pitch."),
    dict(t="step", n="3", title="Track your numbers", body="Average views and engagement rate, once a month. Growth is easier to show than to claim."),
    dict(t="step", n="4", title="Let more managers look", body="One no is one opinion. Be findable by the next one."),
    dict(t="card", title="Turn on discovery so vetted managers *can find you*"),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "A no from one manager isn't a verdict on your content. Here's what to do with it.\n\n"
    "Save this for the next no, and send it to a creator friend who just heard one.\n\n"
    "On TalentLoom your profile stays hidden until you turn on discovery, and only vetted companies can search for creators. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  # ---------------- Added Dec 10: question hook x step layout ----------------
  # TikTok p13 (question hook "Do you know yours?") had the best avg watch so far (2.85s vs ~1-1.8s). Test a question cover.
  # Creator-facing, practical, no invented stats. Planned for Jan 5 on both.
  dict(id="p27", date="2027-01-05", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="Posting a lot but *not growing*? Check these 4."),
    dict(t="step", n="1", title="Your first second", body="Does the first frame or line say what the post is about? If not, people scroll."),
    dict(t="step", n="2", title="One clear niche", body="Could a stranger say what you post about after 3 posts? Pick the lane you enjoy most."),
    dict(t="step", n="3", title="Your first hour", body="Reply to every comment soon after posting. Conversations bring people back."),
    dict(t="step", n="4", title="A rhythm you can keep", body="Three posts a week you can sustain beat seven you can't."),
    dict(t="card", title="When you're ready, let vetted managers *find you*"),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "Posting a lot and still stuck? Before you change everything, check these 4 things.\n\n"
    "Which one is your sticking point? Tell us below, and save this for your next slow week.\n\n"
    "On TalentLoom your profile stays hidden until you turn on discovery, and only vetted companies can search for creators. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  # ---------------- Added Dec 11: step layout x media kit checklist ----------------
  # Save-worthy checklist/step formats are the steadiest TikTok performers (p12 111, p09/p11 ~90-100).
  # Creator-facing, practical, no invented stats. Planned for Jan 7 on both.
  dict(id="p28", date="2027-01-07", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="Your media kit needs *these 4 things*."),
    dict(t="step", n="1", title="Who you are in one line", body="Your niche and your platforms. A brand should get it in 5 seconds."),
    dict(t="step", n="2", title="Current numbers", body="Followers, average views, engagement rate. Put the date next to them."),
    dict(t="step", n="3", title="Who watches", body="Audience basics from your platform insights: top locations and age range."),
    dict(t="step", n="4", title="Proof and contact", body="Past brand work or your 3 best posts, plus one way to reach you."),
    dict(t="card", title="TalentLoom builds your media kit *from your connected accounts*"),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "A media kit doesn't need to be fancy. It needs these 4 things, and they need to be current.\n\n"
    "Save this before your next pitch, and send it to a creator friend who's still using last year's numbers.\n\n"
    "TalentLoom builds your media kit from your connected accounts, so brands see current numbers. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  # ---------------- Added Dec 17: step layout x repeat what worked ----------------
  # Plain how-to step cover, the TikTok format with the most ~75-111 view posts (though p17, also a how-to, stalled at 6).
  # Creator-facing, practical, no invented stats. Planned for Jan 9 on both.
  dict(id="p29", date="2027-01-09", time="11:30", kind="carousel", slides=[
    dict(t="cover", kicker="Save this", title="Turn your *best post* into your next 3"),
    dict(t="step", n="1", title="Find it", body="Sort your last 30 days by views. Then check which one got the most saves."),
    dict(t="step", n="2", title="Name why it worked", body="The topic, the first line or the format? Pick one."),
    dict(t="step", n="3", title="Keep that, change the rest", body="Same topic with a new first line. Same format with a new topic. Or answer a comment."),
    dict(t="step", n="4", title="Compare after a week", body="Keep what held up and drop what didn't. Then do it again next month."),
    dict(t="card", title="Connect your accounts and your stats *update on their own*"),
    dict(t="cta", title="Free for creators 18+", body="talentloom.live"),
  ], caption=(
    "Out of ideas? Your best post already has the next three in it.\n\n"
    "Save this for your next planning day, and tell us below: what was your best post this month about?\n\n"
    "Connect your accounts on TalentLoom and your follower count, average views and engagement rate update on their own. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  # ---------------- Added Dec 19: Reel version of p18 ----------------
  # IG Reels have averaged more reach than carousels, and TikTok failed p18 because photo posts weren't publishing.
  # Planned for TikTok Dec 21 7pm, IG Dec 23 6pm.
  dict(id="r10", date="2026-12-23", time="18:00", kind="reel", scenes=[
    dict(lines=["Do you know your", "*engagement rate?*"], d=2.0, instant=True),
    dict(lines=["Step 1", "Pick your last 10 posts"], d=2.0, step=True),
    dict(lines=["Step 2", "Add likes + comments on each"], d=2.2, step=True),
    dict(lines=["Step 3", "Divide by your followers"], d=2.0, step=True),
    dict(lines=["Step 4", "Times 100, then average"], d=2.2, step=True),
    dict(lines=["Or let TalentLoom", "calculate it for you"], d=2.4, statcard=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "Do you know your engagement rate? Here's how to work it out from your last 10 posts.\n\n"
    "Save this, do the math tonight and drop your number below.\n\n"
    "Or connect your accounts on TalentLoom and your engagement rate updates on its own. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  # ---------------- Added Dec 21: Reel versions of p20 and p21 for TikTok ----------------
  # TikTok photo posts failed twice (p18 Dec 18, p19 Dec 20: Buffer says TikTok photo publishing has issues).
  # These replace the TikTok carousels p20 (Dec 22 7pm) and p21 (Dec 24 7pm). IG keeps the carousels.
  dict(id="r11", date="2026-12-22", time="19:00", kind="reel", scenes=[
    dict(lines=["Got a brand deal?", "*Check these 4 first*"], d=2.0, instant=True),
    dict(lines=["Step 1", "Deliverables and rounds of edits"], d=2.2, step=True),
    dict(lines=["Step 2", "Usage rights: can it run as an ad?"], d=2.4, step=True),
    dict(lines=["Step 3", "Exclusivity: who you can't work with"], d=2.4, step=True),
    dict(lines=["Step 4", "Payment terms, in writing"], d=2.2, step=True),
    dict(lines=["Send a media kit", "*built from your live stats*"], d=2.4, statcard=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "Got a brand deal offer? Check these 4 things before you say yes.\n\n"
    "Save this and send it to a creator friend who just got one.\n\n"
    "TalentLoom builds your media kit from your connected accounts, so brands see current numbers. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  dict(id="r12", date="2026-12-24", time="19:00", kind="reel", scenes=[
    dict(lines=["An \"agency\" DM'd you?", "*Run these 4 checks*"], d=2.0, instant=True),
    dict(lines=["Red flag 1", "They charge you to join"], d=2.2, step=True),
    dict(lines=["Red flag 2", "They guarantee results"], d=2.2, step=True),
    dict(lines=["Red flag 3", "You can't check their work"], d=2.2, step=True),
    dict(lines=["Red flag 4", "They rush you to sign"], d=2.2, step=True),
    dict(lines=["Every company on TalentLoom", "is *vetted* first"], d=2.4),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "An \"agency\" just DM'd you? Run these 4 checks before you reply.\n\n"
    "Save this and send it to a creator friend who just got a DM like that.\n\n"
    "Every company on TalentLoom is vetted before it can search for creators. Free for creators 18+. Link in bio.\n\n"
    + TAGS_CREATOR)),
  # ---------------- Added Dec 22: Reel versions of p22 and p29 for TikTok ----------------
  # TikTok photo posts failed 2 of 2 (Dec 18, Dec 20); r10 video published fine Dec 21. Status page unverified.
  # r13 replaces the TikTok p22 carousel (Dec 26 7pm); r14 is TikTok's version of p29 (Jan 9 7pm). No new claims.
  dict(id="r13", date="2026-12-26", time="19:00", kind="reel", scenes=[
    dict(lines=["A brand asked your rate?", "*Do this first*"], d=2.0, instant=True),
    dict(lines=["Step 1", "Ask for the brief"], d=2.0, step=True),
    dict(lines=["Step 2", "Know your average views"], d=2.2, step=True),
    dict(lines=["Step 3", "Price usage rights and exclusivity"], d=2.4, step=True),
    dict(lines=["Step 4", "Send your quote with a media kit"], d=2.4, step=True),
    dict(lines=["TalentLoom builds your media kit", "*from your connected accounts*"], d=2.4, statcard=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "\"What's your rate?\" Do these 4 things before you answer.\n\n"
    "Save this and send it to a creator friend who's about to quote a brand.\n\n"
    "TalentLoom builds your media kit from your connected accounts, so brands see current numbers. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  dict(id="r14", date="2027-01-09", time="19:00", kind="reel", scenes=[
    dict(lines=["Out of ideas?", "*Use your best post*"], d=2.0, instant=True),
    dict(lines=["Step 1", "Sort last 30 days by views"], d=2.2, step=True),
    dict(lines=["Step 2", "Name why it worked"], d=2.0, step=True),
    dict(lines=["Step 3", "Keep that, change the rest"], d=2.2, step=True),
    dict(lines=["Step 4", "Compare after a week"], d=2.0, step=True),
    dict(lines=["Connect your accounts and", "your stats *update on their own*"], d=2.4, statcard=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "Out of ideas? Your best post already has the next three in it.\n\n"
    "Save this and tell us below: what was your best post this month about?\n\n"
    "Connect your accounts on TalentLoom and your stats update on their own. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  # ---------------- Added Dec 23: Reel versions of p23 and p19 for TikTok ----------------
  # No TikTok photo post has published since Dec 16 (p18, p19 failed); r10, r11 videos published fine.
  # r15 replaces the TikTok p23 carousel (Dec 28 7pm). r16 = p19, which never reached TikTok (Jan 11 7pm). No new claims.
  dict(id="r15", date="2026-12-28", time="19:00", kind="reel", scenes=[
    dict(lines=["A brand went quiet?", "*Follow up like this*"], d=2.0, instant=True),
    dict(lines=["Step 1", "Wait a few business days"], d=2.0, step=True),
    dict(lines=["Step 2", "Reply in the same thread"], d=2.0, step=True),
    dict(lines=["Step 3", "Add something new"], d=2.0, step=True),
    dict(lines=["Step 4", "Ask one easy yes question"], d=2.2, step=True),
    dict(lines=["Send brands a media kit", "*built from your live stats*"], d=2.4, statcard=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "A brand went quiet? Follow up in 4 steps.\n\n"
    "Save this and send it to a creator friend who's waiting on a reply.\n\n"
    "TalentLoom builds your media kit from your connected accounts, so brands see current numbers. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  dict(id="r16", date="2027-01-11", time="19:00", kind="reel", scenes=[
    dict(lines=["Your first brand pitch?", "*Start with one you use*"], d=2.0, instant=True),
    dict(lines=["Step 1", "List 5 brands you buy"], d=2.0, step=True),
    dict(lines=["Step 2", "Find the partnerships contact"], d=2.2, step=True),
    dict(lines=["Step 3", "Keep it to 4 lines"], d=2.0, step=True),
    dict(lines=["Step 4", "Attach your media kit"], d=2.0, step=True),
    dict(lines=["TalentLoom builds your media kit", "*from your live stats*"], d=2.4, statcard=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "The easiest first pitch is a brand you already love on camera.\n\n"
    "Save this and drop a brand you'd love to work with below.\n\n"
    "TalentLoom builds your media kit from your connected accounts, so your numbers are always current. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  # ---------------- Added Dec 24: Reel version of p24 for TikTok ----------------
  # TikTok photo-post status still unconfirmed (p18, p19 failed); 3 of 3 videos since Dec 21 published.
  # r17 replaces the TikTok p24 carousel (Dec 30 7pm). No new claims.
  dict(id="r17", date="2026-12-30", time="19:00", kind="reel", scenes=[
    dict(lines=["Your brand post is live?", "*Now do this*"], d=2.0, instant=True),
    dict(lines=["Step 1", "Send the results a week later"], d=2.2, step=True),
    dict(lines=["Step 2", "Say what worked"], d=2.0, step=True),
    dict(lines=["Step 3", "Ask about next time"], d=2.0, step=True),
    dict(lines=["Step 4", "Add it to your media kit"], d=2.0, step=True),
    dict(lines=["Your TalentLoom stats", "*update on their own*"], d=2.4, statcard=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "The deal isn't over when the post goes live. These 4 steps turn one brand deal into the next.\n\n"
    "Save this for after your next sponsored post.\n\n"
    "Connect your accounts once and your TalentLoom stats update on their own. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  # ---------------- Added Dec 25: Reel versions of p25 and p14 for TikTok ----------------
  # TikTok photo posts failed Dec 18 and Dec 20; 4 of 4 videos since Dec 21 published.
  # r18 replaces the TikTok p25 carousel (Jan 1 7pm). r19 = video of p14, one of the two best
  # TikTok posts so far (87 views, Dec 10), for Jan 13 7pm. No new claims.
  dict(id="r18", date="2027-01-01", time="19:00", kind="reel", scenes=[
    dict(lines=["Set up your creator year", "*in 4 steps*"], d=2.0, instant=True),
    dict(lines=["Step 1", "Write down your starting numbers"], d=2.2, step=True),
    dict(lines=["Step 2", "Say your niche in one line"], d=2.0, step=True),
    dict(lines=["Step 3", "Pick a rhythm you can keep"], d=2.0, step=True),
    dict(lines=["Step 4", "List 5 brands you already use"], d=2.2, step=True),
    dict(lines=["Your TalentLoom stats", "*update on their own*"], d=2.4, statcard=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "New year, clean start. Do these 4 things this week and the rest of the year gets easier.\n\n"
    "Save this, and send it to a creator friend who's making 2027 their year.\n\n"
    "Connect your accounts on TalentLoom and your stats update on their own. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  dict(id="r19", date="2027-01-13", time="19:00", kind="reel", scenes=[
    dict(lines=["Get found by a manager", "*in 4 steps*"], d=2.0, instant=True),
    dict(lines=["Step 1", "Say your niche in line one"], d=2.0, step=True),
    dict(lines=["Step 2", "Pin your 3 best posts"], d=2.0, step=True),
    dict(lines=["Step 3", "Know your numbers"], d=2.0, step=True),
    dict(lines=["Step 4", "Be where they search"], d=2.0, step=True),
    dict(lines=["Make a free TalentLoom profile", "*turn on discovery when ready*"], d=2.4, statcard=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "Managers search by niche first. Make it easy for them to find you.\n\n"
    "Save this and fix one step tonight.\n\n"
    "Make a free TalentLoom profile and turn on discovery when you're ready. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  # ---------------- Added Dec 26: Reel version of p26 for TikTok ----------------
  # TikTok photo posts failed Dec 18 and Dec 20; 5 of 5 videos since Dec 21 published.
  # r20 replaces the TikTok p26 carousel (Jan 3 7pm). No new claims.
  dict(id="r20", date="2027-01-03", time="19:00", kind="reel", scenes=[
    dict(lines=["A manager said no?", "*Do this next*"], d=2.0, instant=True),
    dict(lines=["Step 1", "Ask one question, then thank them"], d=2.2, step=True),
    dict(lines=["Step 2", "Keep your rhythm"], d=2.0, step=True),
    dict(lines=["Step 3", "Track your numbers monthly"], d=2.0, step=True),
    dict(lines=["Step 4", "Let more managers look"], d=2.0, step=True),
    dict(lines=["Turn on discovery", "*so vetted managers can find you*"], d=2.4, statcard=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "A no from one manager isn't a verdict on your content. Here's what to do with it.\n\n"
    "Save this for the next no.\n\n"
    "On TalentLoom only vetted companies can search for creators. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  # ---------------- Added Dec 27: Reel versions of p27, p28 and p16 for TikTok ----------------
  # TikTok photo posts failed Dec 18 and Dec 20; every TikTok video since Dec 21 published.
  # r21 replaces the TikTok p27 carousel (Jan 5 7pm), r22 the p28 carousel (Jan 7 7pm).
  # r23 = video of p16 ("management contract", 86 TikTok views as a photo post), Jan 15 7pm. No new claims.
  dict(id="r21", date="2027-01-05", time="19:00", kind="reel", scenes=[
    dict(lines=["Posting a lot but not growing?", "*Check these 4*"], d=2.0, instant=True),
    dict(lines=["Step 1", "Your first second says what it's about"], d=2.2, step=True),
    dict(lines=["Step 2", "One clear niche"], d=2.0, step=True),
    dict(lines=["Step 3", "Reply in the first hour"], d=2.0, step=True),
    dict(lines=["Step 4", "A rhythm you can keep"], d=2.0, step=True),
    dict(lines=["When you're ready", "*let vetted managers find you*"], d=2.4, statcard=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "Posting a lot and still stuck? Check these 4 things before you change everything.\n\n"
    "Which one is your sticking point? Save this for your next slow week.\n\n"
    "On TalentLoom only vetted companies can search for creators. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  dict(id="r22", date="2027-01-07", time="19:00", kind="reel", scenes=[
    dict(lines=["Your media kit needs", "*these 4 things*"], d=2.0, instant=True),
    dict(lines=["Step 1", "Who you are in one line"], d=2.0, step=True),
    dict(lines=["Step 2", "Current numbers, with the date"], d=2.2, step=True),
    dict(lines=["Step 3", "Who watches"], d=2.0, step=True),
    dict(lines=["Step 4", "Proof and contact"], d=2.0, step=True),
    dict(lines=["TalentLoom builds your media kit", "*from your connected accounts*"], d=2.4, statcard=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "A media kit doesn't need to be fancy. It needs these 4 things, and they need to be current.\n\n"
    "Save this before your next pitch.\n\n"
    "TalentLoom builds your media kit from your connected accounts. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
  dict(id="r23", date="2027-01-15", time="19:00", kind="reel", scenes=[
    dict(lines=["Got a management contract?", "*Find these 4 lines first*"], d=2.0, instant=True),
    dict(lines=["Line 1", "The commission"], d=2.0, step=True),
    dict(lines=["Line 2", "The term, and if it auto-renews"], d=2.2, step=True),
    dict(lines=["Line 3", "The way out"], d=2.0, step=True),
    dict(lines=["Line 4", "The job, written down"], d=2.0, step=True),
    dict(lines=["Can't find one?", "*Ask before you sign*"], d=2.4, statcard=True),
    dict(lines=["Vetted managers, free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "A contract you can't explain back is a contract you shouldn't sign yet.\n\n"
    "Save this for your next offer, and have someone you trust read the full contract too.\n\n"
    "Every company on TalentLoom is vetted before it can search for creators. Free for creators 18+. Link in bio.\n\n"
    + TAGS_CREATOR)),

  # ---------------- Added Dec 29: Reel version of p12 for TikTok ----------------
  # r24 = video of p12 ("30-day creator growth checklist"), without the December framing. Jan 17 7pm. No new claims.
  dict(id="r24", date="2027-01-17", time="19:00", kind="reel", scenes=[
    dict(lines=["Want to grow this month?", "*Do these 4 things*"], d=2.0, instant=True),
    dict(lines=["Step 1", "Pin your 3 best posts"], d=2.0, step=True),
    dict(lines=["Step 2", "Put your niche in your bio"], d=2.0, step=True),
    dict(lines=["Step 3", "Reply to every comment in the first hour"], d=2.2, step=True),
    dict(lines=["Step 4", "Pitch 5 brands you already use"], d=2.0, step=True),
    dict(lines=["Then make your profile", "*so vetted managers can find you*"], d=2.4, statcard=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "Want to grow this month? Start with these 4 things.\n\n"
    "Which one are you doing first? Tell us below, and save this for later.\n\n"
    "On TalentLoom only vetted companies can search for creators. "
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),

  # ---------------- Added Dec 31: new TikTok Reel on privacy + vetted discovery ----------------
  # Safety/discovery topics (r12 fake agency 73, p14 get found, p16 contract) beat brand-deal how-tos
  # over the holidays (r13 2, r15 6, r17 7). Features only from existing captions/Stories
  # (hidden until discovery is on; fields public/companies-only/private; vetted companies). Jan 19 7pm.
  dict(id="r25", date="2027-01-19", time="19:00", kind="reel", scenes=[
    dict(lines=["Want a manager", "*but not a public profile?*"], d=2.0, instant=True),
    dict(lines=["Step 1", "Your profile starts hidden"], d=2.0, step=True),
    dict(lines=["Step 2", "Pick who sees each field"], d=2.0, step=True),
    dict(lines=["Step 3", "Public, companies-only or private"], d=2.2, step=True),
    dict(lines=["Step 4", "Turn on discovery when you're ready"], d=2.2, step=True),
    dict(lines=["Only vetted companies", "*can search for creators*"], d=2.4, statcard=True),
    dict(lines=["Free for creators 18+", "talentloom.live"], d=2.6, end=True),
  ], caption=(
    "You can be findable by managers without putting everything out there.\n\n"
    "On TalentLoom your profile stays hidden until you turn on discovery, and every field can be "
    "public, companies-only or private. Only vetted companies can search for creators.\n\n"
    "Free for creators 18+. Link in bio.\n\n" + TAGS_CREATOR)),
]

# ---------------- Stories: one a day, 9:00am ----------------
STORIES = [
  ("2026-11-05", "hello",   "New here? We're TalentLoom.", "Where growing creators get found by vetted managers.", True),
  ("2026-11-06", "tip",     "Creator tip", "Managers check your engagement before your follower count.", False),
  ("2026-11-07", "ask",     "Quick question", "Do you have a manager yet? Reply YES or NOT YET.", False),
  ("2026-11-08", "tip",     "Sunday reset", "Pin your 3 best posts so new visitors see your strongest work.", False),
  ("2026-11-09", "hello",   "Founding Creator spots", "Join before launch and get featured placement.", True),
  ("2026-11-10", "warn",    "Red flag", "Anyone asking you to pay upfront to be \"managed\" isn't a real manager.", False),
  ("2026-11-11", "ask",     "Tell us", "What's the hardest part of landing brand deals? Reply and we'll make a post on it.", False),
  ("2026-11-12", "tip",     "Creator tip", "Put your niche in the first line of your bio.", False),
  ("2026-11-13", "hello",   "New Reel up", "Build your talent profile in 60 seconds. Check our grid.", False),
  ("2026-11-14", "tip",     "Weekend homework", "Write down your average views on your last 10 posts.", False),
  ("2026-11-15", "count",   "2 days", "TalentLoom goes public on Tuesday.", True),
  ("2026-11-16", "count",   "Tomorrow", "Founding Creators get featured at launch. Last day to join early.", True),
  ("2026-11-17", "live",    "We're live", "Make your free talent profile today.", True),
  ("2026-11-18", "tip",     "Did you know", "Your profile stays hidden until you turn on discovery.", False),
  ("2026-11-19", "tip",     "Engagement rate", "(likes + comments) ÷ followers × 100. We calculate it for you.", False),
  ("2026-11-20", "ask",     "This or that", "Brand deals or affiliate links? Reply with your pick.", False),
  ("2026-11-21", "tip",     "Privacy", "Every field can be public, companies-only or private.", True),
  ("2026-11-22", "tip",     "Sunday reset", "Reply to 10 comments from this week. It counts.", False),
  ("2026-11-23", "tip",     "Know the difference", "Managers guide your career. Agents book deals.", False),
  ("2026-11-24", "warn",    "Before you sign", "Ask for the commission, the length and how to get out. In writing.", False),
  ("2026-11-25", "ask",     "Tell us", "What would you want a manager to help with first?", False),
  ("2026-11-26", "hello",   "Happy Thanksgiving", "Grateful for every creator building something of their own.", False),
  ("2026-11-27", "tip",     "Brand deal season", "Is your media kit up to date? New checklist on our grid.", True),
  ("2026-11-28", "tip",     "Creator tip", "Pitch brands you already use. Your content proves the fit.", False),
  ("2026-11-29", "tip",     "Sunday reset", "Plan next week's posts before Monday hits.", False),
  ("2026-11-30", "hello",   "New month, new goals", "Make December the month you get in front of managers.", True),
  ("2026-12-01", "manager", "Talent managers", "Scout creators with stats pulled from their own accounts.", True),
  ("2026-12-02", "warn",    "Reminder", "A legit manager never charges you to sign.", False),
  ("2026-12-03", "tip",     "One profile", "Instagram, TikTok, YouTube, Facebook, LTK, ShopMy and Amazon.", True),
  ("2026-12-04", "live",    "Your move", "Make your free talent profile before the new year.", True),
]
STORY_TIME = "09:00"
