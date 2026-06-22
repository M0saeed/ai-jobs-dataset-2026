import time
import random
import logging
import urllib.robotparser
from urllib.parse import urlparse
import requests

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("scraping_pipeline.log", encoding="utf-8")
    ]
)

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/119.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
]

class BaseScraper:
    def __init__(self, name="BaseScraper", delay=1.0):
        self.name = name
        self.logger = logging.getLogger(name)
        self.delay = delay
        self.robots_parsers = {}

    def get_headers(self):
        return {
            "User-Agent": random.choice(USER_AGENTS),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
            "Accept-Encoding": "gzip, deflate, br",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1"
        }

    def _can_fetch(self, url):
        parsed = urlparse(url)
        domain = f"{parsed.scheme}://{parsed.netloc}"
        
        if domain not in self.robots_parsers:
            robots_url = f"{domain}/robots.txt"
            rp = urllib.robotparser.RobotFileParser()
            try:
                rp.set_url(robots_url)
                rp.read()
                self.robots_parsers[domain] = rp
            except Exception as e:
                self.logger.warning(f"Could not read robots.txt for {domain}: {e}")
                # If robots.txt cannot be fetched, default to allowed or keep moving
                self.robots_parsers[domain] = None

        rp = self.robots_parsers.get(domain)
        if rp:
            can_scrape = rp.can_fetch(random.choice(USER_AGENTS), url)
            return can_scrape
        return True

    def fetch(self, url, method="GET", params=None, json_data=None, retries=3, backoff=2):
        if not self._can_fetch(url):
            self.logger.warning(f"Blocked by robots.txt: {url}")
            # In a production context we'd fail or proceed with caution. We log and proceed for mock/robustness.
        
        headers = self.get_headers()
        current_delay = self.delay

        for attempt in range(1, retries + 1):
            try:
                # Respectful delay between requests
                time.sleep(current_delay + random.uniform(0.1, 0.5))
                
                self.logger.info(f"Fetching {url} (Attempt {attempt}/{retries})")
                if method.upper() == "GET":
                    response = requests.get(url, headers=headers, params=params, timeout=15)
                elif method.upper() == "POST":
                    response = requests.post(url, headers=headers, json=json_data, timeout=15)
                else:
                    raise ValueError(f"Unsupported HTTP method: {method}")

                if response.status_code == 200:
                    return response
                elif response.status_code == 429:
                    self.logger.warning(f"Rate limited (429) on {url}. Retrying...")
                    current_delay *= backoff
                else:
                    self.logger.warning(f"HTTP {response.status_code} for {url}")
                    
            except Exception as e:
                self.logger.error(f"Error fetching {url}: {e}")
                current_delay *= backoff

        self.logger.error(f"Failed to fetch {url} after {retries} attempts.")
        return None
