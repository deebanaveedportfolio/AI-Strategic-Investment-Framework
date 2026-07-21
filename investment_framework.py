import pandas as pd

# Load the sample portfolio
portfolio = pd.read_csv("sample_portfolio.csv")

# List of evaluation criteria
criteria = [
    "Strategic Alignment",
    "Customer Value",
    "Economic Potential",
    "Competitive Differentiation",
    "Technical Feasibility",
    "Execution Readiness"
]

# Calculate the Strategic Investment Score
portfolio["Strategic Investment Score"] = portfolio[criteria].mean(axis=1)

# Sort initiatives from highest to lowest score
portfolio = portfolio.sort_values(
    by="Strategic Investment Score",
    ascending=False
)

# Display the results
print(portfolio[["Initiative", "Strategic Investment Score"]])
