"""Excel file reading and data validation"""
import pandas as pd
import logging
from pathlib import Path
from typing import Tuple, Optional

logger = logging.getLogger(__name__)

class ExcelReader:
    """Handles reading and validating Excel files"""
    
    # Expected column names (flexible matching)
    BUSINESS_LINE_COL = "Business Line"
    REVENUE_THIS_MONTH_COL = "Revenue (This Month)"
    REVENUE_LAST_YEAR_COL = "Revenue (Last Year)"
    
    # Alternative column names to check
    ALT_COLUMNS = {
        "Revenue This Month": REVENUE_THIS_MONTH_COL,
        "Revenue Last Year (Same Month)": REVENUE_LAST_YEAR_COL,
        "Revenue Last Year": REVENUE_LAST_YEAR_COL,
    }
    
    @staticmethod
    def read_excel(file_path: str) -> pd.DataFrame:
        """
        Read Excel file and return DataFrame
        
        Args:
            file_path: Path to the Excel file
            
        Returns:
            DataFrame with revenue data
            
        Raises:
            FileNotFoundError: If file doesn't exist
            ValueError: If file structure is invalid
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"Excel file not found: {file_path}")
        
        logger.info(f"Reading Excel file: {file_path}")
        
        try:
            df = pd.read_excel(file_path)
        except Exception as e:
            raise ValueError(f"Error reading Excel file: {e}")
        
        # Normalize column names (strip whitespace, handle case)
        df.columns = df.columns.str.strip()
        
        # Try to map alternative column names
        column_mapping = {}
        for alt_name, standard_name in ExcelReader.ALT_COLUMNS.items():
            if alt_name in df.columns and standard_name not in df.columns:
                column_mapping[alt_name] = standard_name
        
        if column_mapping:
            df = df.rename(columns=column_mapping)
        
        # Validate structure
        ExcelReader._validate_structure(df)
        
        logger.info(f"Successfully read {len(df)} rows from Excel file")
        return df
    
    @staticmethod
    def _validate_structure(df: pd.DataFrame) -> None:
        """
        Validate that the DataFrame has the required columns and data
        
        Args:
            df: DataFrame to validate
            
        Raises:
            ValueError: If structure is invalid
        """
        required_cols = [
            ExcelReader.BUSINESS_LINE_COL,
            ExcelReader.REVENUE_THIS_MONTH_COL,
            ExcelReader.REVENUE_LAST_YEAR_COL,
        ]
        
        missing_cols = [col for col in required_cols if col not in df.columns]
        
        if missing_cols:
            available_cols = ", ".join(df.columns.tolist())
            raise ValueError(
                f"Missing required columns: {', '.join(missing_cols)}\n"
                f"Available columns: {available_cols}"
            )
        
        # Check for empty DataFrame
        if df.empty:
            raise ValueError("Excel file is empty")
        
        # Check for missing values in required columns
        for col in required_cols:
            if df[col].isna().all():
                raise ValueError(f"Column '{col}' has no data")
        
        logger.info("Excel file structure validated successfully")

