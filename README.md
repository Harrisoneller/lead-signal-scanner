# Free Consulting Lead Signal Scanner

**For Harrison Eller** — Independent Consultant | Data Analytics, AI/ML, Industrial Optimization, Energy & Gas Turbines

A completely free, open-source system that scans Reddit, X, and the web daily for *high-intent signals* — people and companies actively looking for help with data analytics, data science, reliability engineering, industrial analytics, energy analysis, gas turbines, predictive modeling, and related consulting work.

No paid tools. No scraping LinkedIn (against TOS). Runs on GitHub Actions. Outputs a clean daily report with ready-to-customize outreach drafts.

## Why This Works for You
- Your edge: ASME-published NOx prediction model (MAE 0.55–0.7 ppm), real-time AWS pipelines for 80k+ nodes, 50+ gas turbines monitored, 2.2% avg efficiency gains, Bluebeam + AVEVA PI implementations, business analytics MS.
- Broad net (data analytics / data science / reliability / industrial / energy / gas turbine) but high-precision intent filtering so you only see real opportunities.
- Zero cost. Full control. Easy to extend.

## Quick Start (5 minutes)

1. **Fork this repo** to your GitHub account.

2. **Set up Reddit API** (free, takes 2 min):
   - Go to https://www.reddit.com/prefs/apps
   - Create a new app → "script"
   - Name: `lead-scanner`
   - Redirect URI: `http://localhost:8080`
   - Copy:
     - Client ID (under the app name)
     - Client Secret
     - User Agent (you can use `HarrisonEller/lead-scanner v1.0`)

3. **Add GitHub Secrets** (Settings → Secrets and variables → Actions):
   - `REDDIT_CLIENT_ID`
   - `REDDIT_CLIENT_SECRET`
   - `REDDIT_USER_AGENT` (e.g. `HarrisonEller/lead-scanner v1.0`)
   - `REDDIT_USERNAME` (your Reddit username)
   - `REDDIT_PASSWORD` (your Reddit password — used only for PRAW auth, never logged)

   (Optional for X/Twitter — create free bearer token at developer.twitter.com):
   - `TWITTER_BEARER_TOKEN`

4. **Enable the workflow**:
   - Go to Actions tab → "Daily Lead Scan" → Run workflow (or wait for daily run at 14:00 UTC)

5. **First run** will create an Issue titled `Daily Leads – YYYY-MM-DD` with:
   - Curated high-intent posts
   - Why it matched your keywords
   - Suggested outreach message (customized with your wins)
   - Direct link to post

Review, pick the best 2–3, tweak the message, reach out via LinkedIn comment/message or email. Close the issue when done.

## How It Works (Architecture)

```
Daily GitHub Action (free)
        │
        ▼
Reddit Scanner (PRAW) + X Scanner (tweepy) + Google Alerts RSS
        │
        ▼
Intent Filter (topic + buying-signal keywords)
        │
        ▼
Lead Scorer (engagement + recency + keyword strength)
        │
        ▼
Report Generator (beautiful Markdown + personalized templates)
        │
        ▼
GitHub Issue (or commit to /reports/) + optional Slack/Discord webhook
```

## Customization (Super Easy)

Edit `config/keywords.json`:

```json
{
  "topic_keywords": [
    "data analytics", "data science", "data scientist", "reliability engineer",
    "industrial analytics", "energy analytics", "energy analysis", "energy consulting",
    "gas turbine", "industrial data", "predictive analytics", "predictive modeling",
    "predictive maintenance", "machine learning", "AI consultant", "business analytics",
    "data pipeline", "ETL", "dashboard", "KPI analysis", "ROI"
  ],
  "intent_keywords": [
    "looking for", "need help with", "seeking", "hiring", "recommend a",
    "anyone know a good", "struggling with", "consultant for", "freelance",
    "need a data", "help with predictive", "looking to hire"
  ],
  "subreddits": [
    "forhire", "dataanalysis", "datascience", "MachineLearning", "consulting",
    "bigdata", "engineering", "reliability", "energy", "OilAndGas", "industrial",
    "PredictiveMaintenance", "automation", "businessintelligence", "dataengineering",
    "supplychain", "manufacturing"
  ],
  "min_score": 5,
  "max_age_hours": 48
}
```

Add any new keywords anytime — the scanner picks them up on next run.

## Outreach Templates (Included)

Two ready-to-use templates in `/templates/`:

- `linkedin_message.md` — Short, value-first, references your ASME paper + specific win
- `email_template.md` — Slightly longer, for when you find an email

The generator auto-fills:
- Their exact pain point
- Relevant proof point from your background (turbine, AWS pipeline, Bluebeam, etc.)
- Clear next step (15-min call)

Example generated snippet:
> "Saw your post in r/dataanalysis about struggling with predictive modeling on sensor data — I built a similar DNN for gas turbine NOx that flagged stale CEMS readings and quantified a 1 ppm improvement after nozzle cleaning. Happy to share the exact approach if helpful?"

## Extending It (Advanced but Free)

- Add more subreddits or keywords anytime
- Add Slack/Discord webhook (free) — just add `SLACK_WEBHOOK` secret
- Add Google Alerts RSS feed (create alert → get RSS URL → add to config)
- Run locally: `python scripts/scan.py --local` (great for testing)

## Roadmap / Future Free Upgrades (You Can Add Later)

- Auto-score leads 1–10 using simple rules + optional free LLM (Groq/HuggingFace)
- Track sent outreach in a local CSV (prevents duplicates)
- Weekly "top 5" digest
- Simple web UI (Streamlit, deploy free on Hugging Face Spaces)

## Support & Iteration

This is built specifically for your skillset and preferred workflow. If a keyword isn't catching the right posts, or you want tighter filtering on "gas turbine" vs general "energy", just edit `config/keywords.json` and re-run.

**Let's ship leads this week.**

Run the first manual workflow now → review the issue → send your first 2–3 messages.

You already have the proof (ASME paper + real turbine results). This system just gets you in front of the people who are actively looking.

Ship it. 🚀

---

**Next action for you**: After forking, add the 5 Reddit secrets, then manually trigger the workflow. Drop the first issue link here and I'll help you review the leads and refine the first outreach messages.