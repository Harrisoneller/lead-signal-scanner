#!/usr/bin/env python3
"""
Reddit Intent Signal Scanner
Free, runs in GitHub Actions or locally.
"""

import os
import json
import praw
from datetime import datetime, timedelta, timezone
from typing import List, Dict, Any
import re

def load_config() -> Dict[str, Any]:
    with open("config/keywords.json", "r") as f:
        return json.load(f)

def get_reddit_client() -> praw.Reddit:
    return praw.Reddit(
        client_id=os.environ["REDDIT_CLIENT_ID"],
        client_secret=os.environ["REDDIT_CLIENT_SECRET"],
        user_agent=os.environ.get("REDDIT_USER_AGENT", "lead-scanner/1.0"),
        username=os.environ.get("REDDIT_USERNAME"),
        password=os.environ.get("REDDIT_PASSWORD"),
    )

def matches_intent(text: str, intent_keywords: List[str]) -> bool:
    text_lower = text.lower()
    return any(phrase in text_lower for phrase in intent_keywords)

def score_post(post: Any, topic_keywords: List[str]) -> int:
    score = 0
    text = f"{post.title} {post.selftext}".lower()
    
    # Topic match strength
    for kw in topic_keywords:
        if kw.lower() in text:
            score += 2
    
    # Engagement
    score += min(post.score // 2, 8)
    score += min(post.num_comments // 2, 6)
    
    # Recency (higher for newer)
    age_hours = (datetime.now(timezone.utc) - datetime.fromtimestamp(post.created_utc, tz=timezone.utc)).total_seconds() / 3600
    if age_hours < 6:
        score += 5
    elif age_hours < 24:
        score += 3
    elif age_hours < 48:
        score += 1
    
    # Title has strong intent
    if any(w in post.title.lower() for w in ["looking for", "need help", "hiring", "seeking consultant"]):
        score += 4
    
    return score

def scan_reddit() -> List[Dict[str, Any]]:
    config = load_config()
    reddit = get_reddit_client()
    
    leads = []
    seen_ids = set()
    
    for sub_name in config["subreddits"]:
        try:
            subreddit = reddit.subreddit(sub_name)
            for post in subreddit.new(limit=50):  # recent 50 per sub
                if post.id in seen_ids:
                    continue
                seen_ids.add(post.id)
                
                text = f"{post.title} {post.selftext}"
                if not matches_intent(text, config["intent_keywords"]):
                    continue
                
                score = score_post(post, config["topic_keywords"])
                if score < config.get("min_score", 3):
                    continue
                
                age_hours = (datetime.now(timezone.utc) - datetime.fromtimestamp(post.created_utc, tz=timezone.utc)).total_seconds() / 3600
                if age_hours > config.get("max_age_hours", 72):
                    continue
                
                lead = {
                    "source": "reddit",
                    "id": post.id,
                    "subreddit": sub_name,
                    "title": post.title,
                    "url": f"https://reddit.com{post.permalink}",
                    "text_snippet": (post.selftext or post.title)[:280],
                    "score": score,
                    "created_utc": post.created_utc,
                    "num_comments": post.num_comments,
                    "upvotes": post.score,
                    "author": str(post.author),
                }
                leads.append(lead)
        except Exception as e:
            print(f"Error scanning r/{sub_name}: {e}")
            continue
    
    # Dedup + sort by score
    leads.sort(key=lambda x: x["score"], reverse=True)
    return leads[:25]  # top 25 max

if __name__ == "__main__":
    leads = scan_reddit()
    with open("/tmp/reddit_leads.json", "w") as f:
        json.dump(leads, f, indent=2)
    print(f"Found {len(leads)} Reddit leads")