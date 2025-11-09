"""AI-powered commentary generation using Azure OpenAI"""
import logging
import time
import pandas as pd
from openai import AzureOpenAI
from typing import Optional
from src.config import Config

logger = logging.getLogger(__name__)

class CommentaryGenerator:
    """Generates intelligent commentary using Azure OpenAI"""
    
    def __init__(self):
        """Initialize Azure OpenAI client"""
        Config.validate()
        
        self.client = AzureOpenAI(
            api_key=Config.AZURE_OPENAI_API_KEY,
            api_version=Config.AZURE_OPENAI_API_VERSION,
            azure_endpoint=Config.AZURE_OPENAI_ENDPOINT,
        )
        self.model = Config.AZURE_OPENAI_MODEL
        self.max_retries = Config.MAX_RETRIES
        self.timeout = Config.TIMEOUT_SECONDS
    
    def generate_commentary(self, row_data: dict) -> str:
        """
        Generate commentary for a single business line
        
        Args:
            row_data: Dictionary with business line data
            
        Returns:
            Generated commentary string
        """
        prompt = self._create_prompt(row_data)
        
        for attempt in range(self.max_retries):
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a financial analyst providing concise, professional commentary on revenue performance. Focus on key insights and actionable observations."
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    temperature=0.3,  # Lower temperature for more consistent, professional output
                    max_tokens=150,   # Keep commentary concise
                )
                
                commentary = response.choices[0].message.content.strip()
                logger.debug(f"Generated commentary for {row_data['business_line']}")
                return commentary
                
            except Exception as e:
                logger.warning(f"Attempt {attempt + 1}/{self.max_retries} failed: {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(2 ** attempt)  # Exponential backoff
                else:
                    logger.error(f"Failed to generate commentary after {self.max_retries} attempts")
                    return self._fallback_commentary(row_data)
        
        return self._fallback_commentary(row_data)
    
    def _create_prompt(self, row_data: dict) -> str:
        """Create prompt for commentary generation"""
        bl = row_data['business_line']
        this_month = row_data['revenue_this_month']
        last_year = row_data['revenue_last_year']
        abs_diff = row_data['absolute_difference']
        pct_change = row_data['percentage_change']
        
        # Format numbers nicely
        def format_number(num):
            if pd.isna(num) or num == float('inf'):
                return "N/A"
            return f"{num:,.0f}".replace(",", ".")
        
        def format_percentage(pct):
            if pd.isna(pct) or pct == float('inf'):
                return "N/A"
            sign = "+" if pct >= 0 else ""
            return f"{sign}{pct:.1f}%"
        
        prompt = f"""Analyze the revenue performance for this business line and provide a concise, professional commentary (2-3 sentences maximum).

Business Line: {bl}
Revenue This Month: {format_number(this_month)}
Revenue Last Year (Same Month): {format_number(last_year)}
Absolute Difference: {format_number(abs_diff)}
Percentage Change: {format_percentage(pct_change)}

Provide commentary that:
1. Describes the performance (growth/decline/stability)
2. Highlights the magnitude if significant (>10% change or >20% change)
3. Suggests action if there's a decline (>5% decrease)

Keep it professional and concise."""
        
        return prompt
    
    def _fallback_commentary(self, row_data: dict) -> str:
        """Generate fallback commentary if API fails"""
        pct_change = row_data['percentage_change']
        abs_diff = row_data['absolute_difference']
        
        if pd.isna(pct_change):
            return "Unable to calculate percentage change. Please review data manually."
        
        if abs(pct_change) > 20:
            direction = "significant growth" if pct_change > 0 else "significant decline"
            return f"⚠️ {direction.capitalize()} of {abs(pct_change):.1f}% detected. Requires immediate attention."
        elif abs(pct_change) > 10:
            direction = "strong growth" if pct_change > 0 else "notable decline"
            return f"{direction.capitalize()} of {abs(pct_change):.1f}%. Recommend investigation."
        elif abs(pct_change) > 5:
            direction = "growth" if pct_change > 0 else "decline"
            return f"Moderate {direction} of {abs(pct_change):.1f}%. Monitor trend."
        else:
            return "Revenue remains relatively stable with minimal change from previous year."

