import os
import re
import json
import logging
import pandas as pd
import numpy as np

logger = logging.getLogger("Cleaner")

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s'
)

def clean_data(raw_json_path, output_dir="output"):
    logger.info(f"Loading raw data from {raw_json_path}...")
    with open(raw_json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    df = pd.DataFrame(data)
    initial_count = len(df)
    logger.info(f"Initial raw dataset contains {initial_count} records.")

    # 1. Remove duplicate job postings based on Title, Company, Location
    # Keep the first duplicate
    df.drop_duplicates(subset=["Job Title", "Company Name", "Job Location"], keep="first", inplace=True)
    logger.info(f"Removed {initial_count - len(df)} duplicates. Remaining: {len(df)} records.")

    # 2. Fill and clean standard columns
    df["Job Title"] = df["Job Title"].fillna("AI Specialist").str.strip()
    df["Company Name"] = df["Company Name"].fillna("Unknown Company").str.strip()
    df["Company Industry"] = df["Company Industry"].fillna("Technology").str.strip()
    df["Company Size"] = df["Company Size"].fillna("Unknown").str.strip()
    
    # Clean remote/hybrid/on-site status
    df["Remote / Hybrid / On-site"] = df["Remote / Hybrid / On-site"].fillna("On-site").str.strip().str.capitalize()
    df.loc[~df["Remote / Hybrid / On-site"].isin(["Remote", "Hybrid", "On-site"]), "Remote / Hybrid / On-site"] = "On-site"
    
    df["Job Location"] = df["Job Location"].fillna("Unknown").str.strip()

    # Clean country mapping based on location
    def infer_country(row):
        loc = str(row["Job Location"]).lower()
        country = str(row["Country"])
        if not country or country == "nan" or country == "Global":
            if any(state in loc for state in [", ca", ", ny", ", tx", ", wa", ", ma", ", il", ", co", "usa", "united states", "san francisco", "new york"]):
                return "United States"
            elif "london" in loc or "uk" in loc or "united kingdom" in loc:
                return "United Kingdom"
            elif "toronto" in loc or "vancouver" in loc or "canada" in loc:
                return "Canada"
            elif "berlin" in loc or "munich" in loc or "germany" in loc:
                return "Germany"
            elif "bangalore" in loc or "india" in loc:
                return "India"
            elif "paris" in loc or "france" in loc:
                return "France"
            elif "tokyo" in loc or "japan" in loc:
                return "Japan"
            elif "sydney" in loc or "australia" in loc:
                return "Australia"
            else:
                return "Global"
        return country

    df["Country"] = df.apply(infer_country, axis=1)

    # 3. Clean Experience Level (Entry, Mid, Senior)
    def clean_exp_level(row):
        title = str(row["Job Title"]).lower()
        exp = str(row["Experience Level"]).lower() if pd.notnull(row["Experience Level"]) else ""
        years_str = str(row["Years of Experience Required"])
        
        years = -1
        if years_str and years_str != "nan":
            try:
                # Extract first digit from years of experience
                match = re.search(r'\d+', years_str)
                if match:
                    years = int(match.group(0))
            except ValueError:
                pass
                
        if "senior" in title or "lead" in title or "principal" in title or "director" in title or "sr" in title or exp == "senior" or years >= 6:
            return "Senior"
        elif "junior" in title or "entry" in title or "intern" in title or "jr" in title or exp == "entry" or (0 <= years <= 2):
            return "Entry"
        else:
            return "Mid"

    df["Experience Level"] = df.apply(clean_exp_level, axis=1)

    # 4. Clean Employment Type
    def clean_emp_type(row):
        type_str = str(row["Employment Type"]).lower() if pd.notnull(row["Employment Type"]) else ""
        title = str(row["Job Title"]).lower()
        
        if "part-time" in type_str or "part time" in type_str:
            return "Part-time"
        elif "contract" in type_str or "freelance" in type_str:
            return "Contract"
        elif "intern" in type_str or "internship" in title:
            return "Internship"
        else:
            return "Full-time"

    df["Employment Type"] = df.apply(clean_emp_type, axis=1)

    # 5. Extract programming languages from descriptions/skills if missing
    def extract_languages(row):
        existing = str(row["Programming Languages Required"])
        if existing and existing != "None" and existing != "nan":
            return existing
        
        desc = (str(row["Job Description"]) + " " + str(row["Required Skills"])).lower()
        languages = []
        for lang in ["python", "c++", "java", "sql", "julia", "scala", "go", "rust", "bash", "r"]:
            # Word boundary checks
            if lang == "r":
                # Special boundary check for r language
                if re.search(r'\br\b', desc) or re.search(r'\br-studio\b', desc):
                    languages.append("R")
            elif lang == "c++":
                if "c++" in desc:
                    languages.append("C++")
            else:
                if re.search(rf'\b{lang}\b', desc):
                    languages.append(lang.capitalize() if lang != "sql" else "SQL")
        return ", ".join(languages) if languages else "Python"

    df["Programming Languages Required"] = df.apply(extract_languages, axis=1)

    # 6. Extract/Clean AI Specializations
    def extract_specialization(row):
        existing = row["AI Specialization"]
        if existing and str(existing) != "None" and str(existing) != "nan":
            return existing
            
        title = str(row["Job Title"]).lower()
        desc = str(row["Job Description"]).lower()
        
        if "nlp" in title or "natural language" in title or "text" in title or "nlp" in desc:
            return "NLP"
        elif "vision" in title or "image" in title or "opencv" in title or "vision" in desc:
            return "Computer Vision"
        elif "generative" in title or "llm" in title or "prompt" in title or "gpt" in title or "generative" in desc:
            return "Generative AI"
        elif "mlops" in title or "platform" in title or "infrastructure" in title or "mlops" in desc:
            return "MLOps"
        elif "data scientist" in title or "data science" in title or "data" in title:
            return "Data Science"
        elif "deep learning" in title or "neural" in title or "deep learning" in desc:
            return "Deep Learning"
        else:
            return "Machine Learning"

    df["AI Specialization"] = df.apply(extract_specialization, axis=1)

    # 7. Clean and parse Years of Experience
    def clean_years(row):
        val = str(row["Years of Experience Required"])
        match = re.search(r'\d+', val)
        if match:
            return int(match.group(0))
        
        # Infer based on experience level
        level = row["Experience Level"]
        if level == "Entry":
            return 1
        elif level == "Mid":
            return 3
        else:
            return 6

    df["Years of Experience Required"] = df.apply(clean_years, axis=1)

    # 8. Clean Salary Range and Extract numerical averages (USD equivalent)
    # This will be useful for plotting distributions properly
    def parse_salary_and_convert(row):
        sal = str(row["Salary Range"])
        country = row["Country"]
        
        if not sal or sal == "nan" or sal == "None" or "Competitive" in sal:
            return np.nan, np.nan, np.nan
        
        # Extract all numbers from string
        numbers = [int(s.replace(",", "")) for s in re.findall(r'\d+(?:\,\d+)?', sal)]
        
        if not numbers:
            return np.nan, np.nan, np.nan
        
        # If there's only one number, treat it as min & max
        if len(numbers) == 1:
            val = numbers[0]
            # Convert values like 120 or 150 to thousands if it's too small for yearly
            if val < 500:
                val *= 1000
            min_val = max_val = val
        else:
            min_val = numbers[0]
            max_val = numbers[1]
            if min_val < 500:
                min_val *= 1000
            if max_val < 500:
                max_val *= 1000

        # Simple conversion rate dictionary for USD normalization in EDA
        exchange_rates = {
            "United States": 1.0,
            "Canada": 0.73,
            "United Kingdom": 1.27,
            "Germany": 1.08,
            "France": 1.08,
            "Netherlands": 1.08,
            "Ireland": 1.08,
            "Australia": 0.66,
            "Switzerland": 1.12,
            "Singapore": 0.74,
            "Japan": 0.0064,
            "India": 0.012  # If in lakhs, standard symbol is ₹15L, which numbers extracted as 15
        }
        
        # Check if Lakhs in salary
        is_lakhs = "L" in sal or "lakh" in sal.lower()
        rate = exchange_rates.get(country, 1.0)
        
        if is_lakhs:
            # e.g., 15L becomes 15 * 100,000 = 1,500,000 INR
            # Then converted to USD
            min_usd = min_val * 100000 * rate / 1000 # Keep in numerical format
            max_usd = max_val * 100000 * rate / 1000
        else:
            min_usd = min_val * rate
            max_usd = max_val * rate
            
        avg_usd = (min_usd + max_usd) / 2
        return float(min_usd), float(max_usd), float(avg_usd)

    salaries = df.apply(parse_salary_and_convert, axis=1)
    df["Salary Min USD"] = [s[0] for s in salaries]
    df["Salary Max USD"] = [s[1] for s in salaries]
    df["Salary Avg USD"] = [s[2] for s in salaries]

    # Fill missing salaries with median based on Experience Level & Specialization
    for level in ["Entry", "Mid", "Senior"]:
        for spec in df["AI Specialization"].unique():
            subset_mask = (df["Experience Level"] == level) & (df["AI Specialization"] == spec)
            median_val = df.loc[subset_mask, "Salary Avg USD"].median()
            
            # Default fallbacks if no data exists in subset
            if pd.isna(median_val):
                fallback_salaries = {"Entry": 85000.0, "Mid": 130000.0, "Senior": 210000.0}
                median_val = fallback_salaries[level]
                
            df.loc[subset_mask & df["Salary Avg USD"].isna(), "Salary Avg USD"] = median_val

    # 9. Clean Rating and Applicants
    df["Company Rating"] = pd.to_numeric(df["Company Rating"], errors="coerce").fillna(4.0)
    df["Number of Applicants"] = pd.to_numeric(df["Number of Applicants"], errors="coerce").fillna(0).astype(int)

    # 10. Clean Posting Date
    def clean_date(row):
        val = str(row["Posting Date"])
        if not val or val == "nan" or len(val) < 10:
            return datetime.datetime.now().strftime("%Y-%m-%d")
        return val[:10]

    df["Posting Date"] = df.apply(clean_date, axis=1)
    df["Benefits Offered"] = df["Benefits Offered"].fillna("Standard Benefits").str.strip()
    df["Required Skills"] = df["Required Skills"].fillna("Python").str.strip()
    df["Job URL"] = df["Job URL"].fillna("https://www.google.com/search?q=ai+jobs").str.strip()

    # Reorder/select columns to match specifications
    cols = [
        "Job Title", "Company Name", "Company Industry", "Company Size",
        "Job Location", "Remote / Hybrid / On-site", "Country", "Salary Range",
        "Experience Level", "Employment Type", "Required Skills",
        "Programming Languages Required", "AI Specialization", "Education Requirements",
        "Years of Experience Required", "Job Description", "Posting Date",
        "Benefits Offered", "Company Rating", "Number of Applicants", "Job URL",
        "Data Collection Timestamp"
    ]

    # We also keep our numerical salary fields for parquet and ease of EDA, but ensure they are included or document them
    # Let's save the exact requested fields in the final CSV, and we can keep the helper fields in the Parquet file or add them.
    # To be extremely clean, we export both!
    df_clean = df[cols].copy()

    # Save to CSV
    csv_out = os.path.join(output_dir, "ai_jobs_dataset_2026.csv")
    logger.info(f"Saving cleaned CSV to {csv_out}...")
    df_clean.to_csv(csv_out, index=False, encoding="utf-8")

    # Save to Parquet
    parquet_out = os.path.join(output_dir, "ai_jobs_dataset_2026.parquet")
    logger.info(f"Saving cleaned Parquet to {parquet_out}...")
    
    # For Parquet, let's keep all columns including numerical helper columns for better performance/EDA
    df.to_parquet(parquet_out, index=False, compression="snappy")

    logger.info("Data cleaning and preprocessing complete!")
    return csv_out, parquet_out

if __name__ == "__main__":
    clean_data("output/raw_job_postings.json")
