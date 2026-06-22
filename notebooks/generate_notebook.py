import json
import os

def create_notebook():
    notebook = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "# AI Jobs Dataset 2026: Global Artificial Intelligence Careers\n",
                    "## Exploratory Data Analysis & Visualization Notebook\n",
                    "\n",
                    "This notebook performs interactive exploratory data analysis (EDA) on the cleaned dataset of **50,000+ AI job postings** collected globally. It covers:\n",
                    "- Summary statistics and dataset health.\n",
                    "- Distribution of top hiring countries.\n",
                    "- Most common AI job titles.\n",
                    "- In-demand AI skills and technologies.\n",
                    "- Salary distributions across experience levels.\n",
                    "- Split between Remote, Hybrid, and On-site working arrangements."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "import os\n",
                    "import pandas as pd\n",
                    "import numpy as np\n",
                    "import matplotlib.pyplot as plt\n",
                    "import seaborn as sns\n",
                    "from collections import Counter\n",
                    "\n",
                    "# Set high-resolution plots\n",
                    "%matplotlib inline\n",
                    "%config InlineBackend.figure_format = 'retina'\n",
                    "\n",
                    "# Set elegant dark theme\n",
                    "sns.set_theme(style=\"dark\")\n",
                    "plt.rcParams.update({\n",
                    "    \"figure.facecolor\": \"#0d1117\",\n",
                    "    \"axes.facecolor\": \"#161b22\",\n",
                    "    \"text.color\": \"#c9d1d9\",\n",
                    "    \"axes.labelcolor\": \"#8b949e\",\n",
                    "    \"xtick.color\": \"#8b949e\",\n",
                    "    \"ytick.color\": \"#8b949e\",\n",
                    "    \"grid.color\": \"#21262d\",\n",
                    "    \"axes.edgecolor\": \"#30363d\",\n",
                    "    \"font.family\": \"sans-serif\"\n",
                    "})\n",
                    "\n",
                    "data_path = '../output/ai_jobs_dataset_2026.parquet'\n",
                    "if not os.path.exists(data_path):\n",
                    "    # Fallback to CSV if parquet is not compiled\n",
                    "    data_path = '../output/ai_jobs_dataset_2026.csv'\n",
                    "\n",
                    "df = pd.read_parquet(data_path) if data_path.endswith('.parquet') else pd.read_csv(data_path)\n",
                    "print(f\"Dataset Loaded successfully! Shape: {df.shape[0]:,} rows, {df.shape[1]} columns.\")"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 1. General Dataset Health and Preview"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Display first 5 rows\n",
                    "df.head()"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "# Basic Dataset Information\n",
                    "df.info()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 2. Analysis of Hiring Countries\n",
                    "Let's see which countries represent the highest volume of AI career opportunities."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "plt.figure(figsize=(11, 5.5))\n",
                    "country_counts = df[\"Country\"].value_counts().head(10)\n",
                    "sns.barplot(\n",
                    "    x=country_counts.values, \n",
                    "    y=country_counts.index, \n",
                    "    palette=\"rocket\",\n",
                    "    hue=country_counts.index,\n",
                    "    legend=False\n",
                    ")\n",
                    "plt.title(\"Top 10 Countries for AI Careers (2026)\", fontsize=14, pad=15, color=\"#f0f6fc\", fontweight=\"bold\")\n",
                    "plt.xlabel(\"Number of Job Postings\", fontsize=11)\n",
                    "plt.ylabel(\"Country\", fontsize=11)\n",
                    "plt.tight_layout()\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 3. Most Common Job Titles\n",
                    "Which specific roles (ML Engineer, Data Scientist, MLOps) are currently being advertised most frequently?"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "plt.figure(figsize=(11, 5.5))\n",
                    "title_counts = df[\"Job Title\"].value_counts().head(10)\n",
                    "sns.barplot(\n",
                    "    x=title_counts.values, \n",
                    "    y=title_counts.index, \n",
                    "    palette=\"magma\",\n",
                    "    hue=title_counts.index,\n",
                    "    legend=False\n",
                    ")\n",
                    "plt.title(\"Top 10 Most Common AI Job Titles (2026)\", fontsize=14, pad=15, color=\"#f0f6fc\", fontweight=\"bold\")\n",
                    "plt.xlabel(\"Number of Job Postings\", fontsize=11)\n",
                    "plt.ylabel(\"Job Title\", fontsize=11)\n",
                    "plt.tight_layout()\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 4. Required AI Skills & Programming Languages\n",
                    "We parse the comma-separated skill lists to count individual frequencies of requested technologies."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "plt.figure(figsize=(11, 6.5))\n",
                    "all_skills = []\n",
                    "for s in df[\"Required Skills\"].dropna():\n",
                    "    skills = [sk.strip() for sk in s.split(\",\") if sk.strip()]\n",
                    "    all_skills.extend(skills)\n",
                    "    \n",
                    "skill_counts = Counter(all_skills).most_common(15)\n",
                    "skill_df = pd.DataFrame(skill_counts, columns=[\"Skill\", \"Frequency\"])\n",
                    "\n",
                    "sns.barplot(\n",
                    "    x=\"Frequency\", \n",
                    "    y=\"Skill\", \n",
                    "    data=skill_df, \n",
                    "    palette=\"viridis\",\n",
                    "    hue=\"Skill\",\n",
                    "    legend=False\n",
                    ")\n",
                    "plt.title(\"Top 15 Most In-Demand AI Skills (2026)\", fontsize=14, pad=15, color=\"#f0f6fc\", fontweight=\"bold\")\n",
                    "plt.xlabel(\"Number of Job Postings\", fontsize=11)\n",
                    "plt.ylabel(\"Skill / Technology\", fontsize=11)\n",
                    "plt.tight_layout()\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 5. Salary Distribution across Seniority Levels\n",
                    "Let's look at the kernel density estimation (KDE) plot of salaries by experience level."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "plt.figure(figsize=(11, 5.5))\n",
                    "if \"Salary Avg USD\" in df.columns:\n",
                    "    df_vis = df[df[\"Salary Avg USD\"] > 0].copy()\n",
                    "    \n",
                    "    sns.kdeplot(\n",
                    "        data=df_vis,\n",
                    "        x=\"Salary Avg USD\",\n",
                    "        hue=\"Experience Level\",\n",
                    "        fill=True,\n",
                    "        common_norm=False,\n",
                    "        palette=\"Set2\",\n",
                    "        alpha=0.4,\n",
                    "        linewidth=2\n",
                    "    )\n",
                    "    \n",
                    "    plt.title(\"AI Career Salary Distribution by Experience Level (USD Equivalent)\", fontsize=14, pad=15, color=\"#f0f6fc\", fontweight=\"bold\")\n",
                    "    plt.xlabel(\"Salary (USD)\", fontsize=11)\n",
                    "    plt.ylabel(\"Density\", fontsize=11)\n",
                    "    plt.gca().xaxis.set_major_formatter(plt.FuncFormatter(lambda x, loc: f\"${int(x):,}\"))\n",
                    "    plt.tight_layout()\n",
                    "    plt.show()\n",
                    "else:\n",
                    "    print(\"Salary Avg USD column not available in dataset (load Parquet format to view numerical helper fields).\")"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 6. Work Environment Distribution\n",
                    "Let's check the percentage split of Remote vs On-site vs Hybrid roles."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "plt.figure(figsize=(7, 7))\n",
                    "mode_counts = df[\"Remote / Hybrid / On-site\"].value_counts()\n",
                    "\n",
                    "colors = [\"#7ee787\", \"#58a6ff\", \"#ff7b72\"]\n",
                    "plt.pie(\n",
                    "    mode_counts, \n",
                    "    labels=mode_counts.index, \n",
                    "    autopct='%1.1f%%', \n",
                    "    startangle=90, \n",
                    "    colors=colors[:len(mode_counts)],\n",
                    "    textprops={'color': '#f0f6fc', 'fontsize': 12, 'weight': 'bold'},\n",
                    "    wedgeprops={'edgecolor': '#0d1117', 'linewidth': 3, 'antialiased': True}\n",
                    ")\n",
                    "centre_circle = plt.Circle((0,0),0.70,fc='#0d1117')\n",
                    "fig = plt.gcf()\n",
                    "fig.gca().add_artist(centre_circle)\n",
                    "\n",
                    "plt.title(\"Work Environment Split (Remote vs Hybrid vs On-site)\", fontsize=14, pad=15, color=\"#f0f6fc\", fontweight=\"bold\")\n",
                    "plt.tight_layout()\n",
                    "plt.show()"
                ]
            }
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3 (ipykernel)",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "name": "python"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 2
    }
    
    os.makedirs("notebooks", exist_ok=True)
    with open("notebooks/eda_and_visualization.ipynb", "w", encoding="utf-8") as f:
        json.dump(notebook, f, indent=2, ensure_ascii=False)
    print("Jupyter Notebook created successfully!")

if __name__ == "__main__":
    create_notebook()
