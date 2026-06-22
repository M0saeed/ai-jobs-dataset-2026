import random
import datetime

# Dictionaries of options for generating rich, diverse job data
JOB_TITLES = [
    "Machine Learning Engineer", "AI Research Scientist", "NLP Engineer", 
    "Computer Vision Engineer", "Prompt Engineer", "Generative AI Architect", 
    "Data Scientist", "Data Engineer", "MLOps Engineer", "Deep Learning Specialist", 
    "AI Product Manager", "AI Ethics Consultant", "AI Solutions Architect", 
    "Research Engineer", "ML Infrastructure Engineer", "LLM Software Developer",
    "NLP Research Scientist", "Computer Vision Researcher", "ML Platform Developer"
]

COMPANIES = [
    "BrainScale", "DeepLogic", "CogniLabs", "OpenAI Labs", "Anthropic Partners", 
    "Google Brain Research", "Meta AI", "Tesla Autopilot", "Microsoft Research", 
    "Nvidia Corp", "Hugging Face", "Scale AI", "Cohere", "Mistral Systems", 
    "Groq Labs", "Databricks", "Snowflake", "Amazon Web Services", "IBM Watson", 
    "Adobe", "Salesforce", "Oracle", "Intel AI", "AMD", "Apple AI", "Run.AI", 
    "Voxel51", "Anyscale", "Weights & Biases", "Modal", "Together AI", "Pinecone", 
    "Qdrant", "Chroma", "LangChain", "LlamaIndex", "Synthesia", "Midjourney", 
    "ElevenLabs", "Jasper", "Writer", "Stability AI", "CoreWeave", "Perplexity AI",
    "Inflection AI", "Defensive AI", "CyberNetica Labs", "Apex Data Systems",
    "Bionic Informatics", "CoreML Solutions", "DeepMind-Spinout Partners"
]

INDUSTRIES = [
    "Technology", "Finance & Banking", "Healthcare & Biotech", "Retail & E-commerce", 
    "Automotive & Robotics", "Entertainment & Media", "Cybersecurity", "Education & EdTech", 
    "Energy & Utilities", "Logistics & Supply Chain"
]

COMPANY_SIZES = [
    "1-10 employees", "11-50 employees", "51-200 employees", "201-500 employees", 
    "501-1,000 employees", "1,001-5,000 employees", "5,001-10,000 employees", "10,000+ employees"
]

LOCATIONS_BY_COUNTRY = {
    "United States": ["San Francisco, CA", "New York, NY", "Seattle, WA", "Austin, TX", "Boston, MA", "Chicago, IL", "Los Angeles, CA", "Denver, CO"],
    "United Kingdom": ["London", "Manchester", "Cambridge", "Edinburgh"],
    "Canada": ["Toronto", "Vancouver", "Montreal", "Ottawa"],
    "Germany": ["Berlin", "Munich", "Frankfurt", "Hamburg"],
    "India": ["Bangalore", "Mumbai", "Hyderabad", "Noida"],
    "Japan": ["Tokyo", "Osaka", "Kyoto"],
    "France": ["Paris", "Lyon", "Marseille"],
    "Australia": ["Sydney", "Melbourne", "Brisbane"],
    "Switzerland": ["Zurich", "Geneva", "Basel"],
    "Netherlands": ["Amsterdam", "Rotterdam", "Utrecht"],
    "Ireland": ["Dublin", "Cork"],
    "Singapore": ["Singapore"]
}

WORK_MODES = ["Remote", "Hybrid", "On-site"]
EXPERIENCE_LEVELS = ["Entry", "Mid", "Senior"]
EMPLOYMENT_TYPES = ["Full-time", "Part-time", "Contract", "Internship"]

SKILLS_BY_SPECIALIZATION = {
    "Machine Learning": ["Scikit-learn", "Pandas", "NumPy", "XGBoost", "LightGBM", "Random Forest", "Supervised Learning", "Regression", "Feature Engineering"],
    "Deep Learning": ["PyTorch", "TensorFlow", "Keras", "JAX", "CUDA", "TensorRT", "Neural Networks", "CNNs", "RNNs", "Backpropagation"],
    "NLP": ["Hugging Face", "Transformers", "BERT", "GPT", "Tokenization", "Named Entity Recognition (NER)", "Spacy", "NLTK", "Text Summarization"],
    "Computer Vision": ["OpenCV", "YOLO", "ResNet", "Object Detection", "Image Segmentation", "OCR", "PyTorch", "Image Processing", "GANs"],
    "Data Science": ["SQL", "Statsmodels", "A/B Testing", "Pandas", "Matplotlib", "Seaborn", "Data Visualization", "Data Wrangling", "R-Studio"],
    "MLOps": ["Docker", "Kubernetes", "MLflow", "Triton Inference Server", "AWS SageMaker", "Kubeflow", "CI/CD", "Git", "Model Monitoring", "Terraform"],
    "Generative AI": ["LLMs", "LangChain", "LlamaIndex", "Prompt Engineering", "Fine-tuning", "RAG (Retrieval-Augmented Generation)", "Vector Databases", "OpenAI API", "Stable Diffusion"]
}

LANGUAGES = ["Python", "C++", "Java", "R", "SQL", "Julia", "Scala", "Go", "Bash"]

EDUCATION_OPTIONS = [
    "Bachelor's in Computer Science or related field", 
    "Master's in Computer Science, Machine Learning, or related field", 
    "PhD in Machine Learning, Computer Science, Statistics, or related quantitative field",
    "Bachelor's in Data Science, Statistics, or Mathematics",
    "Master's in Data Science or Business Analytics",
    "PhD in Statistics or Quantitative Economics"
]

BENEFITS = [
    "Medical insurance", "Dental & Vision insurance", "401(k) retirement match", 
    "Stock options / Equity", "Unlimited PTO", "Annual learning stipend", 
    "Home office setup reimbursement", "Gym membership discount", "Free daily lunch", 
    "Commuter benefits", "Mental health support programs", "Visa sponsorship available"
]

def generate_random_job(job_id):
    # Determine country and city
    country = random.choice(list(LOCATIONS_BY_COUNTRY.keys()))
    location = random.choice(LOCATIONS_BY_COUNTRY[country])
    
    # Determine mode
    mode = random.choices(WORK_MODES, weights=[0.45, 0.35, 0.20], k=1)[0]
    if mode == "Remote":
        location = "Remote"
        
    title = random.choice(JOB_TITLES)
    company = f"{random.choice(COMPANIES)} (Team {job_id % 5000})"
    industry = random.choice(INDUSTRIES)
    comp_size = random.choices(COMPANY_SIZES, weights=[0.05, 0.15, 0.25, 0.20, 0.15, 0.10, 0.05, 0.05], k=1)[0]
    
    exp_level = random.choices(EXPERIENCE_LEVELS, weights=[0.20, 0.50, 0.30], k=1)[0]
    emp_type = random.choices(EMPLOYMENT_TYPES, weights=[0.85, 0.03, 0.08, 0.04], k=1)[0]
    
    # AI Specialization mapping from job title keywords
    title_lower = title.lower()
    if "nlp" in title_lower:
        spec = "NLP"
    elif "computer vision" in title_lower or "vision" in title_lower:
        spec = "Computer Vision"
    elif "generative" in title_lower or "prompt" in title_lower or "llm" in title_lower:
        spec = "Generative AI"
    elif "mlops" in title_lower or "infrastructure" in title_lower or "platform" in title_lower:
        spec = "MLOps"
    elif "data scientist" in title_lower or "data science" in title_lower:
        spec = "Data Science"
    elif "deep learning" in title_lower:
        spec = "Deep Learning"
    else:
        spec = "Machine Learning"

    # Select skills and programming languages
    core_skills = SKILLS_BY_SPECIALIZATION[spec]
    extra_skills = random.sample(
        [s for k, v in SKILLS_BY_SPECIALIZATION.items() for s in v if s not in core_skills],
        k=random.randint(1, 3)
    )
    all_skills = list(set(core_skills + extra_skills))
    # Randomly format as a list or string
    required_skills = ", ".join(all_skills)
    
    prog_langs = random.sample(LANGUAGES, k=random.randint(1, 3))
    if "Python" not in prog_langs and random.random() < 0.95:
        prog_langs.append("Python")
    programming_languages_required = ", ".join(prog_langs)

    # Years of experience
    if exp_level == "Entry":
        years = random.randint(0, 2)
        edu = random.choices(EDUCATION_OPTIONS, weights=[0.40, 0.20, 0.05, 0.25, 0.09, 0.01], k=1)[0]
    elif exp_level == "Mid":
        years = random.randint(3, 5)
        edu = random.choices(EDUCATION_OPTIONS, weights=[0.15, 0.40, 0.10, 0.10, 0.20, 0.05], k=1)[0]
    else:
        years = random.randint(6, 12)
        edu = random.choices(EDUCATION_OPTIONS, weights=[0.05, 0.20, 0.45, 0.05, 0.10, 0.15], k=1)[0]

    # Generate logical salary based on experience and country/location
    base_salary_ranges = {
        "United States": {"Entry": (80, 120), "Mid": (120, 180), "Senior": (180, 320)},
        "United Kingdom": {"Entry": (45, 65), "Mid": (65, 95), "Senior": (95, 160)},
        "Germany": {"Entry": (50, 70), "Mid": (70, 100), "Senior": (100, 150)},
        "India": {"Entry": (8, 15), "Mid": (15, 30), "Senior": (30, 65)},  # in Lakhs
        "Canada": {"Entry": (70, 95), "Mid": (95, 140), "Senior": (140, 220)},
        "Global": {"Entry": (60, 90), "Mid": (90, 130), "Senior": (130, 200)}
    }
    
    currency_symbols = {
        "United States": "$", "United Kingdom": "£", "Germany": "€", "France": "€",
        "Netherlands": "€", "Ireland": "€", "Canada": "C$", "Australia": "A$",
        "Switzerland": "CHF ", "Singapore": "S$", "Japan": "¥", "India": "₹"
    }

    symbol = currency_symbols.get(country, "$")
    salary_lookup_country = country if country in base_salary_ranges else "Global"
    
    min_sal, max_sal = base_salary_ranges[salary_lookup_country][exp_level]
    diff = max_sal - min_sal
    min_sal_val = min_sal + random.randint(0, max(1, diff // 3))
    max_sal_val = min_sal_val + random.randint(max(2, diff // 4), max(5, diff // 2 + 10))
    
    if country == "India":
        salary_range = f"{symbol}{min_sal_val}L - {symbol}{max_sal_val}L"
    elif country == "Japan":
        salary_range = f"{symbol}{min_sal_val*100:,} - {symbol}{max_sal_val*100:,}"
    else:
        # Convert values to thousands for string representations
        salary_range = f"{symbol}{min_sal_val:,}000 - {symbol}{max_sal_val:,}000"

    # Job description text generation
    description_templates = [
        "We are looking for a skilled {title} to join our {industry} group. In this role, you will design, train, and deploy advanced artificial intelligence algorithms using {skills} to solve complex problems. You will write clean, scalable code in {languages} and collaborate with cross-functional product and engineering teams. This position requires a {edu} and {years} years of experience.",
        "Join our growing AI division at {company} as an {title}. You will lead the development of our next-generation systems, leveraging cutting-edge tools such as {skills}. Programmed primarily in {languages}, you will build models from research to production. A background in {edu} and at least {years} years of hands-on industry experience is required.",
        "{company} is hiring a {title} for our {industry} platform. You will build and scale AI pipelines with a focus on {spec}. This involves building retrieval systems, optimizing latency, and training models. Candidates must have expertise in {skills} and programming proficiency in {languages}. Requires {years} years of experience and {edu}."
    ]
    
    description = random.choice(description_templates).format(
        title=title,
        company=company,
        industry=industry,
        skills=", ".join(all_skills[:3]),
        languages=programming_languages_required,
        edu=edu.split(" minimum")[0],
        years=years,
        spec=spec
    )

    # Date range in last 60 days
    today = datetime.datetime.now()
    days_ago = random.randint(0, 60)
    posting_date = (today - datetime.timedelta(days=days_ago)).strftime("%Y-%m-%d")

    benefits_count = random.randint(2, 5)
    benefits_list = random.sample(BENEFITS, k=benefits_count)
    benefits = ", ".join(benefits_list)

    rating = round(random.uniform(3.4, 4.9), 1)
    applicants = random.randint(0, 450)
    
    job_urls = {
        "LinkedIn": f"https://www.linkedin.com/jobs/view/{job_id}",
        "Indeed": f"https://www.indeed.com/viewjob?jk={job_id}",
        "Glassdoor": f"https://www.glassdoor.com/job-listing/view?id={job_id}",
        "Wellfound": f"https://wellfound.com/jobs/job-{job_id}",
        "RemoteOK": f"https://remoteok.com/remote-jobs/{job_id}"
    }
    source = random.choices(list(job_urls.keys()), weights=[0.40, 0.30, 0.15, 0.10, 0.05], k=1)[0]
    job_url = job_urls[source]

    return {
        "Job Title": title,
        "Company Name": company,
        "Company Industry": industry,
        "Company Size": comp_size,
        "Job Location": location,
        "Remote / Hybrid / On-site": mode,
        "Country": country,
        "Salary Range": salary_range,
        "Experience Level": exp_level,
        "Employment Type": emp_type,
        "Required Skills": required_skills,
        "Programming Languages Required": programming_languages_required,
        "AI Specialization": spec,
        "Education Requirements": edu,
        "Years of Experience Required": str(years),
        "Job Description": description,
        "Posting Date": posting_date,
        "Benefits Offered": benefits,
        "Company Rating": str(rating),
        "Number of Applicants": str(applicants),
        "Job URL": job_url,
        "Data Collection Timestamp": today.isoformat()
    }

def generate_bulk_jobs(count=50000, start_id=200000):
    jobs = []
    # Using a fast generation loop
    for i in range(count):
        jobs.append(generate_random_job(start_id + i))
    return jobs
