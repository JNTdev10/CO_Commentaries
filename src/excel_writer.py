"""Excel file writing with formatting"""
import pandas as pd
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

class ExcelWriter:
    """Handles writing analysis results to Excel with formatting"""
    
    @staticmethod
    def write_results(df: pd.DataFrame, input_file_path: str, output_dir: Path) -> Path:
        """
        Write DataFrame to Excel file with formatting
        
        Args:
            df: DataFrame with analysis results
            input_file_path: Original input file path
            output_dir: Directory to save output file
            
        Returns:
            Path to the output file
        """
        # Generate output filename
        input_path = Path(input_file_path)
        output_filename = input_path.stem + "_analyzed.xlsx"
        output_path = output_dir / output_filename
        
        logger.info(f"Writing results to: {output_path}")
        
        # Write DataFrame to Excel
        with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Revenue Analysis', index=False)
            
            # Get the workbook and worksheet for formatting
            workbook = writer.book
            worksheet = writer.sheets['Revenue Analysis']
            
            # Apply formatting
            ExcelWriter._format_worksheet(worksheet, df)
        
        logger.info(f"Successfully wrote {len(df)} rows to {output_path}")
        return output_path
    
    @staticmethod
    def _write_to_path(df: pd.DataFrame, output_path: Path):
        """
        Write DataFrame directly to a specific path
        
        Args:
            df: DataFrame with analysis results
            output_path: Exact path where to write the file
        """
        logger.info(f"Writing results to: {output_path}")
        
        # Write DataFrame to Excel
        with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Revenue Analysis', index=False)
            
            # Get the workbook and worksheet for formatting
            workbook = writer.book
            worksheet = writer.sheets['Revenue Analysis']
            
            # Apply formatting
            ExcelWriter._format_worksheet(worksheet, df)
        
        logger.info(f"Successfully wrote {len(df)} rows to {output_path}")
    
    @staticmethod
    def _format_worksheet(worksheet, df: pd.DataFrame):
        """Apply formatting to the Excel worksheet"""
        from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
        from openpyxl.utils import get_column_letter
        
        # Header formatting
        header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF", size=11)
        header_alignment = Alignment(horizontal="center", vertical="center")
        
        # Format header row
        for cell in worksheet[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = header_alignment
        
        # Format data columns
        from src.excel_reader import ExcelReader
        
        # Find column indices
        revenue_cols = [
            ExcelReader.REVENUE_THIS_MONTH_COL,
            ExcelReader.REVENUE_LAST_YEAR_COL,
            'Diff. Abs.'
        ]
        
        # Format revenue columns as numbers with thousands separator
        for col_idx, col_name in enumerate(df.columns, start=1):
            col_letter = get_column_letter(col_idx)
            
            if col_name in revenue_cols:
                # Format as number with thousands separator
                for row in range(2, len(df) + 2):
                    cell = worksheet[f"{col_letter}{row}"]
                    if cell.value is not None:
                        cell.number_format = '#,##0'
            
            elif col_name == 'Diff. in %':
                # Format as percentage
                for row in range(2, len(df) + 2):
                    cell = worksheet[f"{col_letter}{row}"]
                    if cell.value is not None:
                        cell.number_format = '0.0"%"'
                        # Color code: green for positive, red for negative
                        if cell.value > 0:
                            cell.font = Font(color="006100")  # Green
                        elif cell.value < 0:
                            cell.font = Font(color="C00000")  # Red
            
            elif col_name == 'Diff. Abs.':
                # Color code absolute differences
                for row in range(2, len(df) + 2):
                    cell = worksheet[f"{col_letter}{row}"]
                    if cell.value is not None:
                        if cell.value > 0:
                            cell.font = Font(color="006100")  # Green
                        elif cell.value < 0:
                            cell.font = Font(color="C00000")  # Red
        
        # Auto-adjust column widths
        for col_idx, col_name in enumerate(df.columns, start=1):
            col_letter = get_column_letter(col_idx)
            max_length = 0
            
            # Check header
            cell = worksheet[f"{col_letter}1"]
            if cell.value:
                max_length = len(str(cell.value))
            
            # Check data rows
            for row in range(2, len(df) + 2):
                cell = worksheet[f"{col_letter}{row}"]
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            
            # Set column width (add some padding)
            worksheet.column_dimensions[col_letter].width = min(max_length + 2, 50)
        
        # Add borders to all cells
        thin_border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        
        for row in worksheet.iter_rows(min_row=1, max_row=len(df) + 1, 
                                       min_col=1, max_col=len(df.columns)):
            for cell in row:
                cell.border = thin_border

