# Quick Start Guide

## 🚀 Getting Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Configure Environment
Make sure you have a `.env` file in the project root with your Azure OpenAI credentials:
```env
AZURE_OPENAI_API_KEY=your_key_here
AZURE_OPENAI_ENDPOINT=https://openai-jan1.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_MODEL=gpt-4o-mini
```

### Step 3: Run the Analysis
```bash
python main.py "Revenue_October.xlsx"
```

The output will be saved to `outputs/Revenue_October_analyzed.xlsx`

## 📝 Expected Excel Format

Your input Excel file should have these columns:
- **Business Line** (Column A)
- **Revenue (This Month)** (Column B)  
- **Revenue (Last Year)** (Column C)

The tool will add:
- **Diff. Abs.** (absolute difference)
- **Diff. in %** (percentage change)
- **Commentary** (AI-generated analysis)

## ⚠️ Important Notes

1. **Number Format**: The tool handles European format (dots as thousands separators, e.g., `150.000` = 150,000)

2. **API Calls**: One API call is made per business line for commentary generation. This may take a few seconds per line.

3. **Output**: By default, a new file is created (original file is preserved). Use `--overwrite` flag to overwrite the original (use with caution!).

## 🔍 Troubleshooting

**"Configuration errors"**
- Check your `.env` file exists and has correct values
- Verify your Azure OpenAI endpoint URL doesn't have a trailing slash

**"Missing required columns"**
- Ensure column names match exactly (case-sensitive)
- Check for extra spaces in column names

**API Errors**
- Verify your API key is correct
- Check if the model name (`gpt-4o-mini`) is available in your Azure deployment
- Ensure you have sufficient API quota

