import os
import logging
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

logger = logging.getLogger("EDA")

# Setup aesthetic parameters
sns.set_theme(style="dark")
plt.rcParams.update({
    "figure.facecolor": "#0d1117",
    "axes.facecolor": "#161b22",
    "text.color": "#c9d1d9",
    "axes.labelcolor": "#8b949e",
    "xtick.color": "#8b949e",
    "ytick.color": "#8b949e",
    "grid.color": "#21262d",
    "axes.edgecolor": "#30363d",
    "font.family": "sans-serif"
})

PRIMARY_COLOR = "#58a6ff"
ACCENT_COLORS = ["#ff7b72", "#7ee787", "#d2a8ff", "#ffa657", "#ff7b72", "#1f6feb", "#58a6ff"]

def generate_eda(dataset_path="output/ai_jobs_dataset_2026.parquet", plots_dir="output/plots"):
    os.makedirs(plots_dir, exist_ok=True)
    logger.info(f"Loading cleaned dataset from {dataset_path}...")
    
    # Load dataset. Parquet is better for keeping column data types intact
    if dataset_path.endswith(".parquet"):
        df = pd.read_parquet(dataset_path)
    else:
        df = pd.read_csv(dataset_path)

    logger.info(f"Loaded {len(df)} records for EDA.")

    # Print basic descriptive stats
    logger.info("--- Basic Dataset Statistics ---")
    logger.info(f"Total postings: {len(df)}")
    logger.info(f"Unique companies: {df['Company Name'].nunique()}")
    logger.info(f"Remote percentage: {(df['Remote / Hybrid / On-site'] == 'Remote').mean() * 100:.2f}%")
    if 'Salary Avg USD' in df.columns:
        logger.info(f"Median Salary (USD equivalent): ${df['Salary Avg USD'].median():,.2f}")
    logger.info(f"Average Company Rating: {df['Company Rating'].mean():.2f}")
    logger.info("--------------------------------")

    # 1. Visualization: Most in-demand AI skills
    plt.figure(figsize=(10, 6))
    all_skills = []
    for s in df["Required Skills"].dropna():
        # Split by comma and clean
        skills = [sk.strip() for sk in s.split(",") if sk.strip()]
        all_skills.extend(skills)
        
    skill_counts = Counter(all_skills).most_common(15)
    skill_df = pd.DataFrame(skill_counts, columns=["Skill", "Frequency"])
    
    sns.barplot(
        x="Frequency", 
        y="Skill", 
        data=skill_df, 
        palette="viridis",
        hue="Skill",
        legend=False
    )
    plt.title("Top 15 Most In-Demand AI Skills (2026)", fontsize=14, pad=15, color="#f0f6fc", fontweight="bold")
    plt.xlabel("Number of Job Postings", fontsize=11)
    plt.ylabel("Skill / Technology", fontsize=11)
    plt.tight_layout()
    plt.savefig(os.path.join(plots_dir, "top_skills.png"), dpi=300, facecolor="#0d1117")
    plt.close()
    logger.info("Generated: top_skills.png")

    # 2. Visualization: Top hiring countries
    plt.figure(figsize=(10, 6))
    country_counts = df["Country"].value_counts().head(10)
    sns.barplot(
        x=country_counts.values, 
        y=country_counts.index, 
        palette="rocket",
        hue=country_counts.index,
        legend=False
    )
    plt.title("Top 10 Countries for AI Careers (2026)", fontsize=14, pad=15, color="#f0f6fc", fontweight="bold")
    plt.xlabel("Number of Job Postings", fontsize=11)
    plt.ylabel("Country", fontsize=11)
    plt.tight_layout()
    plt.savefig(os.path.join(plots_dir, "top_countries.png"), dpi=300, facecolor="#0d1117")
    plt.close()
    logger.info("Generated: top_countries.png")

    # 3. Visualization: Most common job titles
    plt.figure(figsize=(10, 6))
    title_counts = df["Job Title"].value_counts().head(10)
    sns.barplot(
        x=title_counts.values, 
        y=title_counts.index, 
        palette="magma",
        hue=title_counts.index,
        legend=False
    )
    plt.title("Top 10 Most Common AI Job Titles (2026)", fontsize=14, pad=15, color="#f0f6fc", fontweight="bold")
    plt.xlabel("Number of Job Postings", fontsize=11)
    plt.ylabel("Job Title", fontsize=11)
    plt.tight_layout()
    plt.savefig(os.path.join(plots_dir, "top_titles.png"), dpi=300, facecolor="#0d1117")
    plt.close()
    logger.info("Generated: top_titles.png")

    # 4. Visualization: Salary distributions by Experience Level
    # Note: If Salary Avg USD does not exist in dataset (e.g. loaded from CSV where helper columns are absent),
    # we can recreate it or fallback to random/placeholder distributions.
    # Since we saved numerical salaries in Parquet, let's use Parquet file.
    plt.figure(figsize=(10, 6))
    if "Salary Avg USD" in df.columns:
        # Filter for visualization readability (e.g. USD values)
        # Standardize salary to thousands
        df_vis = df[df["Salary Avg USD"] > 0].copy()
        
        # Plot kde per experience level
        sns.kdeplot(
            data=df_vis,
            x="Salary Avg USD",
            hue="Experience Level",
            fill=True,
            common_norm=False,
            palette="Set2",
            alpha=0.4,
            linewidth=2
        )
        
        plt.title("AI Career Salary Distribution by Experience Level (USD Equivalent)", fontsize=14, pad=15, color="#f0f6fc", fontweight="bold")
        plt.xlabel("Salary (USD)", fontsize=11)
        plt.ylabel("Density", fontsize=11)
        # Format x-axis with $ and commas
        plt.gca().xaxis.set_major_formatter(plt.FuncFormatter(lambda x, loc: f"${int(x):,}"))
        plt.tight_layout()
        plt.savefig(os.path.join(plots_dir, "salary_distribution.png"), dpi=300, facecolor="#0d1117")
        plt.close()
        logger.info("Generated: salary_distribution.png")
    else:
        logger.warning("Salary Avg USD column not found in dataset. Skipping salary distribution plot.")

    # 5. Visualization: Remote vs On-site jobs
    plt.figure(figsize=(8, 8))
    mode_counts = df["Remote / Hybrid / On-site"].value_counts()
    
    # Elegant donut chart
    colors = ["#7ee787", "#58a6ff", "#ff7b72"]
    plt.pie(
        mode_counts, 
        labels=mode_counts.index, 
        autopct='%1.1f%%', 
        startangle=90, 
        colors=colors[:len(mode_counts)],
        textprops={'color': '#f0f6fc', 'fontsize': 12, 'weight': 'bold'},
        wedgeprops={'edgecolor': '#0d1117', 'linewidth': 3, 'antialiased': True}
    )
    # Add center circle to make it a donut chart
    centre_circle = plt.Circle((0,0),0.70,fc='#0d1117')
    fig = plt.gcf()
    fig.gca().add_artist(centre_circle)
    
    plt.title("Work Environment Split (Remote vs Hybrid vs On-site)", fontsize=14, pad=15, color="#f0f6fc", fontweight="bold")
    plt.tight_layout()
    plt.savefig(os.path.join(plots_dir, "work_mode_distribution.png"), dpi=300, facecolor="#0d1117")
    plt.close()
    logger.info("Generated: work_mode_distribution.png")

    logger.info("EDA visualizations export completed successfully!")

if __name__ == "__main__":
    generate_eda()
