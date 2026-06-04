from __future__ import annotations

import aiohttp
import feedparser
from datetime import datetime, timedelta
from typing import List, Dict


class NewsService:
    """Real cyber security news service using RSS feeds."""
    
    RSS_FEEDS = [
        {
            "name": "Krebs on Security",
            "url": "https://krebsonsecurity.com/feed/",
            "category": "General",
        },
        {
            "name": "The Hacker News",
            "url": "https://thehackernews.com/feed",
            "category": "General",
        },
        {
            "name": "BleepingComputer",
            "url": "https://www.bleepingcomputer.com/feed/",
            "category": "General",
        },
        {
            "name": "Dark Reading",
            "url": "https://www.darkreading.com/rss.xml",
            "category": "Enterprise",
        },
        {
            "name": "SecurityWeek",
            "url": "https://www.securityweek.com/feed",
            "category": "General",
        },
    ]
    
    @staticmethod
    async def fetch_feed(url: str) -> List[Dict]:
        """Fetch and parse RSS feed."""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    url,
                    timeout=aiohttp.ClientTimeout(total=15)
                ) as response:
                    if response.status == 200:
                        content = await response.text()
                        feed = feedparser.parse(content)
                        
                        articles = []
                        for entry in feed.entries[:10]:  # Limit to 10 articles per feed
                            articles.append({
                                "title": entry.get("title", ""),
                                "link": entry.get("link", ""),
                                "description": entry.get("description", "")[:200],
                                "published": entry.get("published", ""),
                                "source": feed.feed.get("title", ""),
                            })
                        
                        return articles
                    else:
                        return []
        except Exception as e:
            print(f"Error fetching feed {url}: {str(e)}")
            return []
    
    @staticmethod
    async def get_latest_news(limit: int = 20) -> List[Dict]:
        """
        Get latest cyber security news from multiple RSS feeds.
        
        Returns:
            List of news articles sorted by date
        """
        all_articles = []
        
        # Fetch from all feeds
        for feed_config in NewsService.RSS_FEEDS:
            articles = await NewsService.fetch_feed(feed_config["url"])
            for article in articles:
                article["category"] = feed_config["category"]
                all_articles.append(article)
        
        # Sort by publication date (most recent first)
        all_articles.sort(key=lambda x: x.get("published", ""), reverse=True)
        
        return all_articles[:limit]
    
    @staticmethod
    def format_article(article: Dict) -> str:
        """Format article for display."""
        title = article.get("title", "No title")
        link = article.get("link", "")
        description = article.get("description", "")
        source = article.get("source", "Unknown")
        published = article.get("published", "")
        
        return (
            f"📰 <b>{title}</b>\n"
            f"📝 {description[:150]}...\n"
            f"🔗 <a href=\"{link}\">Batafsil</a>\n"
            f"📢 Manba: {source}\n"
            f"🕐 {published}\n"
        )
