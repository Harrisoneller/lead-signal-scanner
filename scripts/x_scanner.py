#!/usr/bin/env python3
"""
X (Twitter) Intent Signal Scanner - Optional
Uses free Twitter API v2 bearer token.
"""

import os
import json
import tweepy
from datetime import datetime, timedelta, timezone
from typing import List, Dict, Any

def load_config() -> Dict[str, Any]:
    with open("config/keywords.json", "r") as f:
        return json.load(f)

def get_twitter_client():
    bearer = os.environ.get("TWITTER_BEARER_TOKEN")
    if not bearer:
        return None
    return tweepy.Client(bearer_token=bearer, wait_on_rate_limit=True)

def scan_x() -> List[Dict[str, Any]]:
    client = get_twitter_client()
    if not client:
        print("No TWITTER_BEARER_TOKEN set — skipping X scan")
        return []
    
    config = load_config()
    query = config.get("x_search_query", "(data analytics OR data science OR reliability engineer OR industrial analytics OR gas turbine OR predictive analytics) (consultant OR freelance OR hiring OR seeking)")
    
    leads = []
    try:
        tweets = client.search_recent_tweets(
            query=query,
            max_results=20,
            tweet_fields=["created_at", "public_metrics", "text", "author_id"],
            expansions=["author_id"],
            user_fields=["username", "name"]
        )
        
        if not tweets.data:
            return []
        
        users = {u.id: u for u in tweets.includes.get("users", [])}
        
        for tweet in tweets.data:
            age_hours = (datetime.now(timezone.utc) - tweet.created_at).total_seconds() / 3600
            if age_hours > 72:
                continue
            
            text = tweet.text.lower()
            score = 0
            for kw in config["topic_keywords"]:
                if kw.lower() in text:
                    score += 2
            for kw in config["intent_keywords"]:
                if kw.lower() in text:
                    score += 3
            
            score += min(tweet.public_metrics.get("like_count", 0) // 2, 5)
            score += min(tweet.public_metrics.get("retweet_count", 0) // 2, 3)
            
            if score < 4:
                continue
            
            user = users.get(tweet.author_id)
            lead = {
                "source": "x",
                "id": tweet.id,
                "title": tweet.text[:120] + "..." if len(tweet.text) > 120 else tweet.text,
                "url": f"https://x.com/{user.username}/status/{tweet.id}",
                "text_snippet": tweet.text[:280],
                "score": score,
                "created_utc": tweet.created_at.timestamp(),
                "author": user.username if user else "unknown",
                "likes": tweet.public_metrics.get("like_count", 0),
            }
            leads.append(lead)
    except Exception as e:
        print(f"X scan error: {e}")
    
    leads.sort(key=lambda x: x["score"], reverse=True)
    return leads[:10]

if __name__ == "__main__":
    leads = scan_x()
    with open("/tmp/x_leads.json", "w") as f:
        json.dump(leads, f, indent=2)
    print(f"Found {len(leads)} X leads")