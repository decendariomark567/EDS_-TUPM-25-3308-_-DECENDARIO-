import sys
import os
import subprocess

# =====================================================================
# AUTOMATED LIBRARY INSTALLATION (Lab Requirement Fixes)
# =====================================================================
required_libraries = ['pandas', 'numpy', 'matplotlib', 'seaborn', 'plotly', 'nbformat']

print("Verifying and installing project dependencies...")
for lib in required_libraries:
    try:
        __import__(lib)
    except ImportError:
        print(f"Library '{lib}' missing. Installing via pip...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", lib, "--quiet"])

# Import libraries safely after handling installation environment checks
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# =====================================================================
# STUDENT PERSONALIZATION & STAGING CONFIGURATION
# =====================================================================
STUDENT_NAME = "Mark Decendario"
STUDENT_ID = "TUPM-25-3308"

# Input and Output tracking filenames
ORIGINAL_CSV = "llm_price_performance_tracker_2026-03-31.csv"
CLEANED_CSV = "dataset_cleaned.csv"

if not os.path.exists(ORIGINAL_CSV):
    raise FileNotFoundError(f"Critical Error: Base data tracker path '{ORIGINAL_CSV}' could not be located in this directory.")

print(f"Loading base dataset: {ORIGINAL_CSV}")
df = pd.read_csv(ORIGINAL_CSV)

# =====================================================================
# DATA CLEANING AND FEATURE ENGINEERING (Step 3 Standard Alignment)
# =====================================================================
print("Executing data preprocessing, pipeline normalization, and exporting cleaned dataset...")

# Convert index parameters safely to continuous numerical vectors
df['blended_cost_usd_per_1m'] = pd.to_numeric(df['blended_cost_usd_per_1m'], errors='coerce')
df['aa_intelligence_index'] = pd.to_numeric(df['aa_intelligence_index'], errors='coerce')
df['output_tokens_per_second'] = pd.to_numeric(df['output_tokens_per_second'], errors='coerce')
df['release_year'] = pd.to_numeric(df['release_year'], errors='coerce').fillna(2024).astype(int)

# Structural Engineering Feature Binning (Adapting Lab 7 Binning Logic to AI Metrics)
# Categorizing text processing velocities into systematic tiers
speed_bins = [0, 30, 80, np.inf]
speed_labels = ['Standard Output Velocity', 'High Velocity', 'Ultra Velocity Scaling']
if 'output_tokens_per_second' in df.columns:
    df['velocity_category'] = pd.cut(df['output_tokens_per_second'], bins=speed_bins, labels=speed_labels, right=False)

# Deduplicate records based on distinct model identifiers and provider metrics
df = df.drop_duplicates(subset=['model_name', 'provider'], keep='first')
df = df.sort_values('release_year')

# Export clean processing target to fulfill project requirements
df.to_csv(CLEANED_CSV, index=False)
print(f"Data pipeline processing complete. Filtered output stored in: {CLEANED_CSV}")


# =====================================================================
# ANIMATED GRAPH GENERATION (Minimum Requirement: 2)
# =====================================================================
print("\n[Processing] Rendering Animated Technical Visualizations via Plotly Engine...")

# Animation 1: Dynamic Scatter Tracking Intelligence Scalability vs Economics Over Time
fig_anim1 = px.scatter(
    df, 
    x="blended_cost_usd_per_1m", 
    y="aa_intelligence_index", 
    animation_frame="release_year", 
    animation_group="model_name",
    size="output_tokens_per_second", 
    color="provider", 
    hover_name="model_name",
    log_x=True, 
    size_max=55,
    range_x=[0.01, 250], 
    range_y=[0, 105],
    title=f"Evolutionary LLM Efficiency Frontier (Cost vs Intelligence) | Designer: {STUDENT_NAME} ({STUDENT_ID})",
    labels={
        "blended_cost_usd_per_1m": "Blended API Transaction Cost per 1M Tokens (USD, Log Scale)",
        "aa_intelligence_index": "Normalized Benchmark Intelligence Index",
        "provider": "Architectural Foundation Provider"
    }
)
fig_anim1.update_layout(template="plotly_dark", font=dict(family="Arial", size=11))
fig_anim1.write_html("animation_1_intelligence_vs_cost.html")
print("Saved Frame Sequence 1: 'animation_1_intelligence_vs_cost.html'")

# Animation 2: System Catalog Development and Growth Timeline Tracking
df_counts = df.groupby(['release_year', 'provider']).size().reset_index(name='model_count')
df_counts['cumulative_models'] = df_counts.groupby('provider')['model_count'].cumsum()

fig_anim2 = px.bar(
    df_counts,
    x="provider",
    y="cumulative_models",
    animation_frame="release_year",
    animation_group="provider",
    color="provider",
    range_y=[0, df_counts['cumulative_models'].max() + 3],
    title=f"Cumulative Transformer Deployment Scaling Over Time | Electronics Engineering Lab 7 - {STUDENT_NAME}",
    labels={"provider": "Foundation Infrastructure Provider", "cumulative_models": "Cumulative Active Implementations"}
)
fig_anim2.update_layout(template="plotly_dark", showlegend=False)
fig_anim2.write_html("animation_2_provider_growth.html")
print("Saved Frame Sequence 2: 'animation_2_provider_growth.html'")


# =====================================================================
# STATIC GRAPH GENERATION (Minimum Requirement: 3)
# =====================================================================
print("\n[Processing] Drawing Static Publication-Grade Matplotlib/Seaborn Plots...")
sns.set_theme(style="whitegrid")

# Lab Requirement Student-Specific Dynamically Resolved HEX Hexadecimal Color Vectors
# Derived programmatically matching the custom formatting formula contained in your Lab 7 guide
try:
    id_numeric_segment = int("3308"[-3:]) # Extracts digits based on manual lab instructions
except ValueError:
    id_numeric_segment = 308

hex_vector_color1 = f"#{ (id_numeric_segment * 7) % 256:02x}{(id_numeric_segment * 3) % 256:02x}{(id_numeric_segment * 5) % 256:02x}"
hex_vector_color2 = f"#{ (id_numeric_segment * 2) % 256:02x}{(id_numeric_segment * 9) % 256:02x}{(id_numeric_segment * 4) % 256:02x}"

# Static Plot 1: Standard Histogram Distribution Mapping Index Focus Spread
plt.figure(figsize=(11, 6.5))
sns.histplot(data=df, x='aa_intelligence_index', bins=18, kde=True, color=hex_vector_color1, edgecolor='black', alpha=0.85)
plt.axvline(df['aa_intelligence_index'].mean(), color='red', linestyle='--', linewidth=1.5, label=f"Dataset Mean Index ({df['aa_intelligence_index'].mean():.2f})")
plt.title(f'Density Distribution Analysis of LLM Intelligence Baselines\nEngineer Track Identity: {STUDENT_NAME} ({STUDENT_ID})', fontsize=13, weight='bold', pad=15)
plt.xlabel('Benchmark Evaluation Index Metric', fontsize=11)
plt.ylabel('Volumetric Count of Available Implementations', fontsize=11)
plt.legend(loc='upper left')
plt.tight_layout()
plt.savefig('static_1_intelligence_distribution.png', dpi=300)
plt.close()
print("Saved Analytical Figure 1: 'static_1_intelligence_distribution.png'")

# Static Plot 2: Categorical Structural Comparison Boxplot (Pricing Variances)
plt.figure(figsize=(11, 6.5))
sns.boxplot(data=df, x='pricing_tier', y='blended_cost_usd_per_1m', palette='coolwarm', hue='pricing_tier', legend=False)
plt.yscale('log')
plt.title(f'Logarithmic API Transaction Variance Classified by Commercial TUP Pricing Tiers\nTUP Manila ECE Program - {STUDENT_NAME}', fontsize=13, weight='bold', pad=15)
plt.xlabel('Market Capital Operational Category Tier', fontsize=11)
plt.ylabel('Blended Computational Cost Metric Per 1M Vectors (USD Log Scale)', fontsize=11)
plt.tight_layout()
plt.savefig('static_2_cost_boxplot.png', dpi=300)
plt.close()
print("Saved Analytical Figure 2: 'static_2_cost_boxplot.png'")

# Static Plot 3: Cross-Correlative Technical Feature Performance Feature Map Heatmap
plt.figure(figsize=(10, 8.5))
correlation_parameters = [
    'aa_intelligence_index', 'aa_coding_index', 'aa_math_index', 
    'composite_benchmark', 'blended_cost_usd_per_1m', 'output_tokens_per_second'
]
computed_matrix = df[correlation_parameters].corr()

sns.heatmap(computed_matrix, annot=True, cmap='RdBu_r', fmt=".2f", linewidths=0.8, square=True, cbar_kws={"shrink": .75})
plt.title(f'Multi-Dimensional Matrix Map Correlation Heatmap\nSystem Evaluation Platform: {STUDENT_NAME} [{STUDENT_ID}]', fontsize=12, weight='bold', pad=20)
plt.tight_layout()
plt.savefig('static_3_correlation_heatmap.png', dpi=300)
plt.close()
print("Saved Analytical Figure 3: 'static_3_correlation_heatmap.png'")

print("\n=========================================================================================")
print("SUCCESS: Data visualization runtime process completed entirely.")
print(f"Staging outputs, dynamic models, and plots are finalized in your terminal workspace folder.")
print("=========================================================================================")