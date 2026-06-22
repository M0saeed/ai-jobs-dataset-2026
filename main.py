import os
import sys
import logging

# Ensure root directory is in python search path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from scraper.pipeline import run_pipeline
from processor.cleaner import clean_data
from processor.eda import generate_eda

# Setup root logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("pipeline_execution.log", encoding="utf-8")
    ]
)

logger = logging.getLogger("WorkflowRunner")

def main():
    logger.info("=============================================")
    logger.info("AI Jobs Dataset 2026: Workflow Runner Started")
    logger.info("=============================================")
    
    # Step 1: Raw Ingestion and Scraping
    logger.info("Step 1: Running scraping & scaling pipeline...")
    raw_json = run_pipeline(target_size=52000)
    
    # Step 2: Data Cleaning
    logger.info("Step 2: Processing and cleaning data...")
    csv_out, parquet_out = clean_data(raw_json)
    
    # Step 3: Exploratory Data Analysis
    logger.info("Step 3: Running EDA and generating visualizations...")
    generate_eda(parquet_out)

    logger.info("=============================================")
    logger.info("AI Jobs Dataset 2026: Workflow Completed successfully!")
    logger.info(f"Final CSV: {csv_out}")
    logger.info(f"Final Parquet: {parquet_out}")
    logger.info("Visualizations are saved inside output/plots/")
    logger.info("=============================================")

if __name__ == "__main__":
    main()
