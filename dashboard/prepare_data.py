"""Clean the Pinterest sample into Tableau-ready files.
Run from the folder that contains Pinterest-posts.csv:  python3 prepare_data.py"""
import json
import pandas as pd

def parse(value, default):
    try:
        return json.loads(value)
    except (TypeError, ValueError):
        return default

df = pd.read_csv("Pinterest-posts.csv")
df["keyword"] = df.discovery_input.map(lambda s: parse(s, {}).get("keyword", ""))
df = df[df.keyword.isin(["dog toys", "cat treats"])].copy()

date = pd.to_datetime(df.date_posted.str.strip('"'), utc=True, errors="coerce")
df["date_posted"] = date.dt.strftime("%Y-%m-%d")
df["weekday"] = date.dt.day_name()
df["hour_utc"] = date.dt.hour
df["segment"] = df.keyword.str.title()
df["format"] = df.post_type.str.title()
df["hit"] = (df.likes >= 10).astype(int)          # "high performer" flag
df["has_comment"] = (df.comments_num > 0).astype(int)
df["follower_tier"] = pd.cut(
    df.followers, [-1, 999, 9999, 99999, float("inf")],
    labels=["1. Under 1K", "2. 1K-10K", "3. 10K-100K", "4. 100K+"])
df["title_length"] = pd.cut(
    df.title.fillna("").str.len(), [-1, 30, 60, float("inf")],
    labels=["1. Short (0-30)", "2. Medium (31-60)", "3. Long (61+)"])

df[["post_id", "url", "segment", "format", "date_posted", "weekday", "hour_utc",
    "user_name", "followers", "follower_tier", "title", "title_length",
    "likes", "comments_num", "hit", "has_comment"]].to_csv("pins_clean.csv", index=False)

tags = df[["post_id", "segment", "likes", "hit"]].assign(
    hashtag=df.hashtags.map(lambda s: parse(s, [])))
tags = tags.explode("hashtag").dropna(subset=["hashtag"])
tags["hashtag"] = tags.hashtag.str.strip().str.lower()
tags.drop_duplicates(["post_id", "hashtag"]).to_csv("hashtags_clean.csv", index=False)
print(len(df), "pins,", len(tags), "hashtag rows")
