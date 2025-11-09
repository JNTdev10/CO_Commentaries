# Data Agent for Controlling Team - Revenue Analysis

Automated monthly revenue analysis tool that reads Excel files, calculates differences, and generates intelligent commentary using Azure OpenAI.

## 🎯 Features

- **Excel Processing**: Reads revenue data from Excel files
- **Automatic Calculations**: Computes absolute and percentage differences
- **AI Commentary**: Generates professional, context-aware commentary using Azure OpenAI
- **Formatted Output**: Creates beautifully formatted Excel files with color-coded results
- **Error Handling**: Robust error handling with retry logic

## 📋 Requirements

- Python 3.8+
- Azure OpenAI account with API access
- Excel files with the following structure:
  - Column A: `Business Line`
  - Column B: `Revenue (This Month)`
  - Column C: `Revenue (Last Year)`

## 🚀 Installation

1. **Clone or download this repository**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   Create a `.env` file in the project root with your Azure OpenAI credentials:
   ```env
   # Azure OpenAI Configuration
   AZURE_OPENAI_API_KEY=your_api_key_here
   AZURE_OPENAI_ENDPOINT=https://openai-jan1.openai.azure.com/
   AZURE_OPENAI_API_VERSION=2024-02-15-preview
   AZURE_OPENAI_MODEL=gpt-4o-mini

   # Application Configuration
   LOG_LEVEL=INFO
   OUTPUT_DIR=outputs
   MAX_RETRIES=3
   TIMEOUT_SECONDS=30
   ```

## 💻 Usage

### Basic Usage

```bash
python main.py "path/to/your/revenue_file.xlsx"
```

### Advanced Options

```bash
# Specify custom output directory
python main.py "Revenue_October.xlsx" --output-dir "custom_output"

# Overwrite the original file (use with caution!)
python main.py "Revenue_October.xlsx" --overwrite
```

### Example

```bash
python main.py "Revenue_October.xlsx"
```

This will:
1. Read the Excel file
2. Calculate differences (absolute and percentage)
3. Generate AI commentary for each business line
4. Create a new file: `Revenue_October_analyzed.xlsx` in the `outputs/` directory

## 📊 Output Format

The output Excel file will contain:
- All original columns
- **Diff. Abs.**: Absolute difference (This Month - Last Year)
- **Diff. in %**: Percentage change
- **Commentary**: AI-generated analysis

### Formatting Features
- Color-coded differences (green for positive, red for negative)
- Professional header styling
- Auto-adjusted column widths
- Number formatting with thousands separators
- Percentage formatting

## 🔍 How It Works

### Solution Architecture

The Revenue Analysis tool follows a data processing pipeline architecture:

```
┌─────────────────────────────────────────────────────────────────┐
│                    SOLUTION ARCHITECTURE                         │
└─────────────────────────────────────────────────────────────────┘

    ┌─────────────────┐
    │  Excel Files    │  Input Source
    │  (Revenue Data) │  • Monthly revenue data
    │                 │  • Multiple business lines
    │  Format:        │  • Excel (.xlsx)
    │  • Business     │
    │    Line         │
    │  • Revenue      │
    │    This Month   │
    │  • Revenue      │
    │    Last Year    │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────────────────────────────────────────────┐
    │         Python Data Agent Pipeline                      │
    │                                                         │
    │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
    │  │   Excel      │→ │  Calculator  │→ │ Commentary   │   │
    │  │   Reader     │  │              │  │ Generator    │   │
    │  │              │  │ • Absolute   │  │              │   │
    │  │ • Validate   │  │   Diff.      │  │ • Azure      │   │
    │  │ • Parse      │  │ • % Change   │  │   OpenAI     │   │
    │  │ • Extract    │  │ • Edge       │  │ • Per-row    │   │
    │  └──────────────┘  └──────────────┘  │   Analysis   │   │
    │                                      │ • Retry      │   │
    │                                      │   Logic      │   │
    │                                      └──────────────┘   │
    │                                                         │
    │  ┌──────────────────────────────────────────────────┐  │
    │  │         Processing Components                    │  │
    │  │  • Data Validation                               │  │
    │  │  • Number Format Conversion (European format)     │  │
    │  │  • Mathematical Calculations                      │  │
    │  │  • AI-Powered Analysis                           │  │
    │  └──────────────────────────────────────────────────┘  │
    └────────┬─────────────────────────────────────────────┘
             │
             │
    ┌────────┴────────┐              ┌──────────────────────┐
    │                 │              │   Logging & Error     │
    │  Analyzed       │              │   Handling            │
    │  Excel Files    │              │                      │
    │                 │              │  • Processing Logs   │
    │  • Original     │              │  • Error Tracking    │
    │    Data         │              │  • Retry Attempts     │
    │  • Diff. Abs.   │              │  • API Failures      │
    │  • Diff. in %   │              └──────────────────────┘
    │  • Commentary   │
    │  • Formatting   │
    │    (Colors,     │
    │     Styles)     │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────────────────────────────────────────────┐
    │              Business Intelligence                       │
    │                                                          │
    │  • Monthly Revenue Analysis                              │
    │  • Performance Trends                                    │
    │  • Actionable Insights                                   │
    │  • Management Reporting                                  │
    │                                                          │
    │  Output Formats:                                         │
    │  • Excel Files (Formatted)                               │
    │  • Structured Data (CSV-ready)                            │
    │  • Analysis Reports                                      │
    └─────────────────────────────────────────────────────────┘
```

**Key Components:**

1. **Input Layer (Excel Files)**
   - Receives monthly revenue data in Excel format
   - Supports multiple business lines
   - Handles European number formatting

2. **Processing Layer (Python Data Agent Pipeline)**
   - **Excel Reader**: Validates and extracts data
   - **Calculator**: Computes differences and percentages
   - **Commentary Generator**: Uses Azure OpenAI for intelligent analysis
   - **Error Handling**: Retry logic and fallback mechanisms

3. **Output Layer (Analyzed Excel Files)**
   - Preserves original data
   - Adds calculated metrics
   - Includes AI-generated commentary
   - Professional formatting applied

4. **Supporting Systems**
   - **Logging & Error Handling**: Tracks processing, errors, and retries
   - **Configuration Management**: Environment-based settings (.env)

5. **Business Intelligence**
   - Final output for decision-making
   - Ready for reporting and analysis
   - Supports further data processing

### Execution Flow

The tool follows a simple sequential architecture with four main steps:

```
1. Read Excel File
   ↓
2. Calculate Differences
   ↓
3. Generate Commentary (per row)
   ↓
4. Write Results to Excel
```

### Step-by-Step Logic

#### Step 1: Excel Reading (`excel_reader.py`)
- Reads the Excel file using pandas
- Validates that required columns exist:
  - `Business Line`
  - `Revenue (This Month)`
  - `Revenue (Last Year)`
- Handles flexible column names (strips whitespace, case-insensitive matching)
- Supports alternative column names (e.g., "Revenue This Month" → "Revenue (This Month)")
- Converts European number format (dots as thousands separators) to numeric values
- Returns a pandas DataFrame for processing

#### Step 2: Calculations (`calculator.py`)
For each business line, the tool calculates:

**Absolute Difference:**
```
Diff. Abs. = Revenue This Month - Revenue Last Year
```

**Percentage Change:**
```
Diff. in % = ((Revenue This Month - Revenue Last Year) / Revenue Last Year) × 100
```

**Edge Case Handling:**
- If `Revenue Last Year = 0` and `Revenue This Month > 0`: Percentage = `∞` (infinite growth)
- If both are `0`: Percentage = `NaN` (undefined)
- If `Revenue Last Year = 0` and `Revenue This Month = 0`: Percentage = `NaN`
- Percentage values are rounded to 1 decimal place

**Number Parsing:**
- Handles European format: `150.000` → `150000`
- Handles decimal commas: `150.000,50` → `150000.50`
- Converts string numbers to float values

#### Step 3: Commentary Generation (`commentary_generator.py`)
For each business line, the tool:

1. **Prepares Data**: Extracts business line name, revenues, differences, and percentage change
2. **Creates Prompt**: Builds a structured prompt with:
   - Business line name
   - Formatted revenue numbers
   - Absolute difference
   - Percentage change
   - Instructions for analysis
3. **Calls Azure OpenAI API**:
   - Uses the configured model (default: `gpt-4o-mini`)
   - System prompt: "You are a financial analyst providing concise, professional commentary..."
   - Temperature: 0.3 (for consistent, professional output)
   - Max tokens: 150 (keeps commentary concise)
4. **Retry Logic**: 
   - Attempts up to `MAX_RETRIES` times (default: 3)
   - Exponential backoff between retries (2^attempt seconds)
5. **Fallback Commentary**: If API fails after all retries, generates rule-based commentary:
   - `>20% change`: "⚠️ Significant growth/decline detected. Requires immediate attention."
   - `>10% change`: "Strong growth/notable decline. Recommend investigation."
   - `>5% change`: "Moderate growth/decline. Monitor trend."
   - `<5% change`: "Revenue remains relatively stable with minimal change from previous year."

**Commentary Quality:**
- Context-aware analysis based on magnitude and direction
- Flags significant changes (>10% or >20%)
- Suggests actions for declining lines
- Professional, concise language (2-3 sentences)

#### Step 4: Excel Writing (`excel_writer.py`)
The tool writes the results with professional formatting:

1. **Creates Output File**: 
   - Default: `{original_filename}_analyzed.xlsx` in `outputs/` directory
   - Option: Overwrite original file (with `--overwrite` flag)

2. **Applies Formatting**:
   - **Header Row**: Blue background (#366092), white bold text, centered
   - **Revenue Columns**: Number format with thousands separator (`#,##0`)
   - **Percentage Column**: Percentage format (`0.0"%"`)
   - **Color Coding**:
     - Green (#006100) for positive values
     - Red (#C00000) for negative values
   - **Column Widths**: Auto-adjusted based on content (max 50 characters)
   - **Borders**: Thin borders around all cells

3. **Preserves Data**: All original columns and data are maintained

### Component Architecture

```
main.py (Orchestrator)
├── Config.load() → Validates .env configuration
├── ExcelReader.read_excel() → Reads and validates Excel
├── Calculator.calculate_differences() → Computes metrics
├── CommentaryGenerator.generate_commentary() → AI analysis (per row)
└── ExcelWriter.write_results() → Writes formatted output
```

### Data Flow

```
Input Excel File
    ↓
[ExcelReader] → DataFrame with 3 columns
    ↓
[Calculator] → DataFrame with 5 columns (+ Diff. Abs., Diff. in %)
    ↓
[CommentaryGenerator] → DataFrame with 6 columns (+ Commentary)
    ↓
[ExcelWriter] → Formatted Excel file
    ↓
Output Excel File (with formatting)
```

### Error Handling

- **File Not Found**: Clear error message with file path
- **Missing Columns**: Lists required vs. available columns
- **Invalid Data**: Handles NaN, empty cells, non-numeric values gracefully
- **API Failures**: Retries with exponential backoff, falls back to rule-based commentary
- **Division by Zero**: Handled in percentage calculation logic
- **Number Parsing Errors**: Logs warning and uses NaN for invalid values

### Performance Considerations

- **Processing Time**: 
  - Excel reading/writing: < 1 second
  - Calculations: < 1 second
  - Commentary generation: ~2-5 seconds per business line (depends on API response time)
- **API Costs**: One API call per business line (configurable via model choice)
- **Memory**: Minimal (processes one row at a time for commentary)

## 🏗️ Project Structure

```
CO_Commentaries/
├── main.py                 # Main entry point
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (create this)
├── src/
│   ├── __init__.py
│   ├── config.py          # Configuration management
│   ├── excel_reader.py    # Excel file reading
│   ├── calculator.py      # Difference calculations
│   ├── commentary_generator.py  # AI commentary generation
│   └── excel_writer.py    # Excel file writing
└── outputs/               # Output directory (created automatically)
```

## 🔧 Configuration

All configuration is done through environment variables in the `.env` file:

- `AZURE_OPENAI_MODEL`: Model to use (default: `gpt-4o-mini`)
- `LOG_LEVEL`: Logging level (DEBUG, INFO, WARNING, ERROR)
- `OUTPUT_DIR`: Directory for output files (default: `outputs`)
- `MAX_RETRIES`: Number of retries for API calls (default: 3)
- `TIMEOUT_SECONDS`: Timeout for API calls (default: 30)

## 🐛 Troubleshooting

### Common Issues

1. **"Configuration errors: AZURE_OPENAI_API_KEY is not set"**
   - Make sure you have a `.env` file with your API key

2. **"Excel file not found"**
   - Check the file path is correct
   - Use quotes around paths with spaces

3. **"Missing required columns"**
   - Ensure your Excel file has the correct column names:
     - `Business Line`
     - `Revenue (This Month)`
     - `Revenue (Last Year)`

4. **API Errors**
   - Check your Azure OpenAI endpoint and API key
   - Verify the model name is available in your Azure deployment
   - Check your API quota/limits

## 📝 Notes

- The tool handles European number format (dots as thousands separators)
- Empty cells and missing data are handled gracefully
- Commentary generation may take time (one API call per business line)
- The tool creates a new file by default to preserve your original data

## 🔒 Security

- Never commit your `.env` file to version control
- Keep your Azure OpenAI API key secure
- All processing happens locally (except API calls to Azure OpenAI)

## 📈 Future Enhancements

Potential improvements for future versions:
- Batch commentary generation for faster processing
- Support for multiple Excel sheets
- Chart generation
- Email report functionality
- Integration with ERP systems

## 📄 License

Internal use for Controlling Team
