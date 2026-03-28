import pandas as pd

# Load both datasets
phishing = pd.read_csv("phishing_urls.csv")
legit = pd.read_csv("url_dataset.csv")

# Combine them FIRST
combined = pd.concat([phishing, legit], ignore_index=True)

# Convert type → label
combined["label"] = combined["type"].apply(
    lambda x: 1 if str(x).lower() == "phishing" else 0
)

# Keep only needed columns
combined = combined[["url", "label"]]

# Clean URLs
combined["url"] = combined["url"].str.lower().str.strip()

# Remove duplicates
combined = combined.drop_duplicates(subset="url")

# Shuffle dataset
combined = combined.sample(frac=1).reset_index(drop=True)

# Save final dataset
combined.to_csv("final_dataset.csv", index=False)

print("✅ Dataset merged successfully!")