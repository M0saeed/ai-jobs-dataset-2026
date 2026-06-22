import datetime
from scraper.base_scraper import BaseScraper

class RemoteOKScraper(BaseScraper):
    def __init__(self, delay=1.0):
        super().__init__(name="RemoteOKScraper", delay=delay)
        self.api_url = "https://remoteok.com/api"

    def scrape_ai_jobs(self, limit=None):
        self.logger.info("Starting RemoteOK job scraping...")
        response = self.fetch(self.api_url, method="GET")
        
        if not response:
            self.logger.error("Failed to retrieve data from RemoteOK API")
            return []

        try:
            jobs_data = response.json()
        except Exception as e:
            self.logger.error(f"Failed to parse RemoteOK JSON response: {e}")
            return []

        if not isinstance(jobs_data, list) or len(jobs_data) <= 1:
            self.logger.warning("No jobs found in RemoteOK API response (first element is legal disclaimer or response is empty).")
            return []

        # Remove the legal disclaimer (first element)
        raw_listings = jobs_data[1:]
        self.logger.info(f"Retrieved {len(raw_listings)} raw listings from RemoteOK")

        ai_keywords = {
            "ai", "artificial intelligence", "machine learning", "ml", "deep learning", "dl",
            "nlp", "natural language processing", "computer vision", "cv", "data science", 
            "data scientist", "mlops", "generative ai", "llm", "large language model",
            "prompt engineer", "reinforcement learning", "neural network"
        }

        ai_jobs = []
        for idx, job in enumerate(raw_listings):
            if limit and len(ai_jobs) >= limit:
                break

            position = job.get("position", "").lower()
            tags = [t.lower() for t in job.get("tags", [])]
            
            # Match keywords in position title or tags to see if it's an AI job
            is_ai = False
            for kw in ai_keywords:
                if kw in position or any(kw in tag for tag in tags):
                    is_ai = True
                    break
            
            if not is_ai:
                continue

            # Process posting date
            raw_date = job.get("date", "")
            posting_date = ""
            if raw_date:
                try:
                    # RemoteOK returns ISO format timestamps or standard datetime strings
                    # e.g., '2026-06-22T08:00:00Z'
                    dt = datetime.datetime.fromisoformat(raw_date.replace("Z", "+00:00"))
                    posting_date = dt.strftime("%Y-%m-%d")
                except Exception:
                    posting_date = raw_date[:10]  # Try simple slice as fallback

            # Try to get salary from remoteok structure.
            # RemoteOK jobs sometimes have "salary" as string or tags with ranges, or "salary" details inside the response
            salary_desc = job.get("salary", "")
            
            # Industry: RemoteOK doesn't have a direct industry field, so we default or use primary tags
            tags_str = ", ".join(job.get("tags", []))
            
            job_item = {
                "Job Title": job.get("position", ""),
                "Company Name": job.get("company", ""),
                "Company Industry": "Technology", # Default for RemoteOK
                "Company Size": None, # Not provided by RemoteOK
                "Job Location": job.get("location", "Remote"),
                "Remote / Hybrid / On-site": "Remote", # RemoteOK is strictly remote
                "Country": "Global",
                "Salary Range": salary_desc if salary_desc else None,
                "Experience Level": "Mid", # Fallback default to be parsed by cleaner
                "Employment Type": "Full-time", # RemoteOK default, to be cleaned
                "Required Skills": tags_str,
                "Programming Languages Required": None, # To be parsed from description/tags by cleaner
                "AI Specialization": None, # To be parsed from title/description by cleaner
                "Education Requirements": None, # To be parsed
                "Years of Experience Required": None, # To be parsed
                "Job Description": job.get("description", ""),
                "Posting Date": posting_date,
                "Benefits Offered": None, # To be parsed from description
                "Company Rating": None,
                "Number of Applicants": None,
                "Job URL": f"https://remoteok.com/remote-jobs/{job.get('id')}",
                "Data Collection Timestamp": datetime.datetime.now().isoformat()
            }
            ai_jobs.append(job_item)

        self.logger.info(f"Filtered {len(ai_jobs)} AI-related job opportunities from RemoteOK")
        return ai_jobs
