# Project Plan: Data Agent for Controlling Team

## 📋 Overview
Building a Data Agent MVP that automates monthly revenue analysis by reading Excel files, calculating differences, and generating intelligent commentary using Azure OpenAI.

## 🎯 Core Requirements

### Input
- Excel file with columns:
  - Business Line (text)
  - Revenue This Month (number)
  - Revenue Last Year - Same Month (number)

### Output
- Same Excel file with added columns:
  - Absolute Difference (number)
  - % Change (percentage)
  - Commentary (text, AI-generated)

## 🏗️ Proposed Architecture

### Option 1: Simple Sequential Approach (MVP)
```
Main Script
  ├── Read Excel (pandas)
  ├── Calculate differences (pandas/numpy)
  ├── Generate commentary (Azure OpenAI API calls)
  └── Write Excel (pandas/openpyxl)
```

**Pros:**
- Simple to implement
- Fast development
- Easy to debug
- Good for MVP

**Cons:**
- Less modular
- Harder to extend later

### Option 2: Agent-Based Architecture (As Described)
```
PLANNER → EXECUTOR → [Data Processor, Calculator, Commentary Generator, Excel Writer] → SYNTHESIZER
```

**Pros:**
- Matches the design document
- More modular and extensible
- Better separation of concerns
- Foundation for future enhancements

**Cons:**
- More complex
- Longer development time
- Might be overkill for MVP

## 💭 Discussion Points

### 1. Architecture Choice
**Question:** Do you want the full agent-based architecture from the document, or a simpler sequential approach for the MVP?

**Recommendation:** Start with a **hybrid approach**:
- Simple sequential flow for MVP
- But organized in modules that can later be wrapped as agents
- This gives us flexibility to evolve

### 2. Azure OpenAI Configuration
**Current .env has:**
- Model: `gpt-4o-mini`
- You requested: `gpt-4.0` if possible

**Question:** 
- Should we use `gpt-4o-mini` (cheaper, faster) or try to use `gpt-4` (more capable)?
- Azure OpenAI might have different model names. We'll need to check what's available in your deployment.

**Recommendation:** 
- Start with `gpt-4o-mini` for MVP (cost-effective)
- Make model configurable so we can switch easily
- Test with both if needed

### 3. Commentary Generation Strategy

**Option A: Per-Row API Calls**
- One API call per business line
- More detailed, context-aware commentary
- Higher API costs
- Slower processing

**Option B: Batch API Call**
- Single API call with all data
- Faster, cheaper
- Less context per line
- Might hit token limits for large files

**Option C: Hybrid**
- Batch small files
- Per-row for large files or when detailed analysis needed

**Recommendation:** Start with **Option A** (per-row) for quality, but make it configurable.

### 4. Error Handling & Edge Cases
- Missing data (empty cells)
- Zero values in "Last Year" (division by zero)
- Negative revenue values
- Invalid Excel format
- API failures/retries

**Question:** How should we handle these?

**Recommendation:** Implement robust error handling with clear error messages.

### 5. Output File Strategy
- Overwrite original file?
- Create new file with suffix (e.g., `_analyzed.xlsx`)?
- Preserve formatting?

**Recommendation:** Create new file by default (safer), with option to overwrite.

### 6. Dependencies & Technology Stack

**Core:**
- `pandas` - Excel reading/writing and data manipulation
- `openpyxl` - Excel formatting (if needed)
- `python-dotenv` - Environment variable management
- `openai` - Azure OpenAI SDK (or `azure-openai`)

**Optional:**
- `langchain` / `langgraph` - If we go full agent architecture
- `redis` - For caching (you have it in .env, but might not need for MVP)

**Question:** Do you want to use LangChain/LangGraph for the agent framework, or keep it simple with direct API calls?

**Recommendation:** Start **without** LangChain for MVP simplicity, add later if needed.

## 📁 Proposed File Structure

```
CO_Commentaries/
├── .env                          # Your environment variables
├── .env.example                  # Template
├── requirements.txt              # Python dependencies
├── main.py                       # Entry point
├── src/
│   ├── __init__.py
│   ├── excel_reader.py          # Excel file reading
│   ├── calculator.py          # Difference calculations
│   ├── commentary_generator.py # Azure OpenAI integration
│   ├── excel_writer.py        # Excel file writing
│   └── config.py              # Configuration management
├── outputs/                     # Output directory (from .env)
│   └── .gitkeep
├── tests/                        # Unit tests (optional for MVP)
│   └── sample_data.xlsx         # Sample test file
├── README.md                     # Usage instructions
└── PROJECT_PLAN.md              # This file
```

## 🚀 Implementation Phases

### Phase 1: Core Setup (30 min)
- [ ] Project structure
- [ ] Dependencies (requirements.txt)
- [ ] Configuration management (.env loading)
- [ ] Basic logging setup

### Phase 2: Excel Processing (30 min)
- [ ] Excel reader module
- [ ] Data validation
- [ ] Calculator module (absolute & % differences)
- [ ] Edge case handling

### Phase 3: Azure OpenAI Integration (45 min)
- [ ] Azure OpenAI client setup
- [ ] Commentary generation function
- [ ] Prompt engineering for quality commentary
- [ ] Error handling & retries

### Phase 4: Excel Writing (20 min)
- [ ] Excel writer module
- [ ] Formatting (currency, percentages)
- [ ] Output file naming

### Phase 5: Main Orchestration (30 min)
- [ ] Main script that ties everything together
- [ ] Command-line interface
- [ ] Error handling & logging

### Phase 6: Testing & Refinement (30 min)
- [ ] Test with sample data
- [ ] Fix bugs
- [ ] Improve commentary quality
- [ ] Documentation

**Total Estimated Time: ~3 hours**

## ❓ Questions for You

1. **Architecture:** Simple sequential or full agent-based?
2. **Model:** Use `gpt-4o-mini` or try to get `gpt-4`?
3. **Commentary:** Per-row calls or batch?
4. **LangChain:** Use framework or direct API calls?
5. **Output:** New file or overwrite?
6. **CLI:** Command-line only, or also a simple GUI/interface?

## 🎯 My Recommendations

For a **simple, working MVP**:
1. ✅ Simple sequential architecture (can evolve later)
2. ✅ Use `gpt-4o-mini` (make it configurable)
3. ✅ Per-row commentary generation
4. ✅ Direct Azure OpenAI SDK (no LangChain for now)
5. ✅ Create new output file
6. ✅ Command-line interface

**Ready to proceed?** Let me know your preferences and I'll start building!

