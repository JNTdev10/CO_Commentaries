"""Calculation logic for revenue differences"""
import pandas as pd
import numpy as np
import logging
from typing import Tuple

logger = logging.getLogger(__name__)

class Calculator:
    """Handles calculation of absolute and percentage differences"""
    
    @staticmethod
    def calculate_differences(df: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate absolute and percentage differences for revenue data
        
        Args:
            df: DataFrame with revenue columns
            
        Returns:
            DataFrame with added 'Diff. Abs.' and 'Diff. in %' columns
        """
        from src.excel_reader import ExcelReader
        
        revenue_this_month = ExcelReader.REVENUE_THIS_MONTH_COL
        revenue_last_year = ExcelReader.REVENUE_LAST_YEAR_COL
        
        # Convert to numeric, handling European number format (dots as thousands separators)
        df = df.copy()
        df[revenue_this_month] = Calculator._parse_numeric(df[revenue_this_month])
        df[revenue_last_year] = Calculator._parse_numeric(df[revenue_last_year])
        
        # Calculate absolute difference
        df['Diff. Abs.'] = df[revenue_this_month] - df[revenue_last_year]
        
        # Calculate percentage difference
        # Handle division by zero and negative values
        df['Diff. in %'] = np.where(
            df[revenue_last_year] != 0,
            ((df[revenue_this_month] - df[revenue_last_year]) / df[revenue_last_year]) * 100,
            np.where(
                df[revenue_this_month] != 0,
                np.inf,  # If last year is 0 but this month has value, it's infinite growth
                np.nan   # If both are 0, percentage is undefined
            )
        )
        
        # Round percentage to 1 decimal place
        df['Diff. in %'] = df['Diff. in %'].round(1)
        
        logger.info(f"Calculated differences for {len(df)} business lines")
        return df
    
    @staticmethod
    def _parse_numeric(series: pd.Series) -> pd.Series:
        """
        Parse numeric values, handling European format (dots as thousands separators)
        
        Args:
            series: Series with numeric values (potentially as strings)
            
        Returns:
            Series with numeric values
        """
        # If already numeric, return as is
        if pd.api.types.is_numeric_dtype(series):
            return series
        
        # Convert to string and replace dots (thousands separators) with nothing
        # Then convert to float
        def parse_value(value):
            if pd.isna(value):
                return np.nan
            try:
                # Remove dots (thousands separators) and convert comma to dot for decimals
                value_str = str(value).replace('.', '').replace(',', '.')
                return float(value_str)
            except (ValueError, TypeError):
                logger.warning(f"Could not parse value: {value}")
                return np.nan
        
        return series.apply(parse_value)
    
    @staticmethod
    def get_row_data(row: pd.Series) -> dict:
        """
        Extract relevant data from a row for commentary generation
        
        Args:
            row: Series representing one row of data
            
        Returns:
            Dictionary with business line, revenues, and differences
        """
        from src.excel_reader import ExcelReader
        
        return {
            'business_line': row[ExcelReader.BUSINESS_LINE_COL],
            'revenue_this_month': row[ExcelReader.REVENUE_THIS_MONTH_COL],
            'revenue_last_year': row[ExcelReader.REVENUE_LAST_YEAR_COL],
            'absolute_difference': row['Diff. Abs.'],
            'percentage_change': row['Diff. in %'],
        }

