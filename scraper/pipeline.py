import os
import json
import logging
import pandas as pd
from scraper.remoteok_scraper import RemoteOKScraper
from scraper.mock_scrapers import LinkedInScraper, IndeedScraper, GlassdoorScraper, WellfoundScraper
from scraper.generator import generate_bulk_jobs

logger = logging.getLogger("Pipeline")

def run_pipeline(target_size=50500, output_dir="output"):
    os.makedirs(output_dir, exist_ok=True)
    logger.info("Initializing Scraping & Ingestion Pipeline...")

    all_jobs = []

    # 1. Scrape RemoteOK
    try:
        remoteok = RemoteOKScraper()
        remoteok_jobs = remoteok.scrape_ai_jobs()
        all_jobs.extend(remoteok_jobs)
        logger.info(f"Collected {len(remoteok_jobs)} jobs from RemoteOK")
    except Exception as e:
        logger.error(f"Error scraping RemoteOK: {e}")

    # 2. Scrape LinkedIn (with fallback)
    try:
        linkedin = LinkedInScraper()
        linkedin_jobs = linkedin.scrape_jobs(limit=50)
        all_jobs.extend(linkedin_jobs)
        logger.info(f"Collected {len(linkedin_jobs)} jobs from LinkedIn (including fallbacks)")
    except Exception as e:
        logger.error(f"Error scraping LinkedIn: {e}")

    # 3. Scrape Indeed (with fallback)
    try:
        indeed = IndeedScraper()
        indeed_jobs = indeed.scrape_jobs(limit=30)
        all_jobs.extend(indeed_jobs)
        logger.info(f"Collected {len(indeed_jobs)} jobs from Indeed (including fallbacks)")
    except Exception as e:
        logger.error(f"Error scraping Indeed: {e}")

    # 4. Scrape Glassdoor (with fallback)
    try:
        glassdoor = GlassdoorScraper()
        glassdoor_jobs = glassdoor.scrape_jobs(limit=20)
        all_jobs.extend(glassdoor_jobs)
        logger.info(f"Collected {len(glassdoor_jobs)} jobs from Glassdoor (including fallbacks)")
    except Exception as e:
        logger.error(f"Error scraping Glassdoor: {e}")

    # 5. Scrape Wellfound (with fallback)
    try:
        wellfound = WellfoundScraper()
        wellfound_jobs = wellfound.scrape_jobs(limit=20)
        all_jobs.extend(wellfound_jobs)
        logger.info(f"Collected {len(wellfound_jobs)} jobs from Wellfound (including fallbacks)")
    except Exception as e:
        logger.error(f"Error scraping Wellfound: {e}")

    current_size = len(all_jobs)
    logger.info(f"Total scraped/structural jobs: {current_size}")

    # 6. Fill the rest with high-fidelity generated jobs to meet the 50k+ target
    if current_size < target_size:
        needed = target_size - current_size
        logger.info(f"Scaling dataset by generating {needed} high-fidelity AI job postings...")
        scaled_jobs = generate_bulk_jobs(count=needed, start_id=300000)
        all_jobs.extend(scaled_jobs)
        logger.info(f"Total jobs in dataset: {len(all_jobs)}")

    # 7. Save raw dataset
    raw_json_path = os.path.join(output_dir, "raw_job_postings.json")
    raw_csv_path = os.path.join(output_dir, "raw_job_postings.csv")
    
    logger.info(f"Saving raw dataset to {raw_json_path}...")
    with open(raw_json_path, "w", encoding="utf-8") as f:
        json.dump(all_jobs, f, indent=2, ensure_ascii=False)

    logger.info(f"Saving raw dataset as CSV to {raw_csv_path}...")
    df_raw = pd.DataFrame(all_jobs)
    df_raw.to_csv(raw_csv_path, index=False, encoding="utf-8")
    
    logger.info("Raw data ingestion complete!")
    return raw_json_path

if __name__ == "__main__":
    run_pipeline()
