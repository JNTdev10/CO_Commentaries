"""Main entry point for the Data Agent - Revenue Analysis"""
import argparse
import logging
import sys
from pathlib import Path
from src.config import Config
from src.excel_reader import ExcelReader
from src.calculator import Calculator
from src.commentary_generator import CommentaryGenerator
from src.excel_writer import ExcelWriter

# Configure logging
logging.basicConfig(
    level=getattr(logging, Config.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

logger = logging.getLogger(__name__)


def main():
    """Main execution function"""
    parser = argparse.ArgumentParser(
        description='Data Agent for Controlling Team - Monthly Revenue Analysis'
    )
    parser.add_argument(
        'input_file',
        type=str,
        help='Path to the input Excel file'
    )
    parser.add_argument(
        '--output-dir',
        type=str,
        default=None,
        help='Output directory (default: from .env or "outputs")'
    )
    parser.add_argument(
        '--overwrite',
        action='store_true',
        help='Overwrite input file instead of creating new file'
    )
    
    args = parser.parse_args()
    
    try:
        # Validate configuration
        logger.info("Validating configuration...")
        Config.validate()
        logger.info("Configuration validated successfully")
        
        # Determine output directory
        output_dir = Path(args.output_dir) if args.output_dir else Config.OUTPUT_DIR
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Step 1: Read Excel file
        logger.info("=" * 60)
        logger.info("Step 1: Reading Excel file...")
        logger.info("=" * 60)
        df = ExcelReader.read_excel(args.input_file)
        
        # Step 2: Calculate differences
        logger.info("=" * 60)
        logger.info("Step 2: Calculating differences...")
        logger.info("=" * 60)
        df = Calculator.calculate_differences(df)
        
        # Step 3: Generate commentary
        logger.info("=" * 60)
        logger.info("Step 3: Generating commentary...")
        logger.info("=" * 60)
        commentary_generator = CommentaryGenerator()
        
        commentaries = []
        total_rows = len(df)
        
        for idx, (_, row) in enumerate(df.iterrows()):
            row_data = Calculator.get_row_data(row)
            logger.info(f"Generating commentary for {row_data['business_line']} ({idx + 1}/{total_rows})...")
            commentary = commentary_generator.generate_commentary(row_data)
            commentaries.append(commentary)
        
        df['Commentary'] = commentaries
        logger.info("Commentary generation completed")
        
        # Step 4: Write results
        logger.info("=" * 60)
        logger.info("Step 4: Writing results...")
        logger.info("=" * 60)
        
        if args.overwrite:
            # Overwrite the original file
            output_path = Path(args.input_file)
            # Write to temporary file first, then replace
            temp_path = output_path.parent / (output_path.stem + '.tmp.xlsx')
            # Write to temp file
            ExcelWriter._write_to_path(df, temp_path)
            # Move temp file to original location
            if temp_path.exists():
                temp_path.replace(output_path)
            logger.info(f"Results written to: {output_path}")
        else:
            output_path = ExcelWriter.write_results(df, args.input_file, output_dir)
            logger.info(f"Results written to: {output_path}")
        
        # Summary
        logger.info("=" * 60)
        logger.info("Analysis completed successfully!")
        logger.info("=" * 60)
        logger.info(f"Processed {total_rows} business lines")
        logger.info(f"Output file: {output_path}")
        
        return 0
        
    except FileNotFoundError as e:
        logger.error(f"File not found: {e}")
        return 1
    except ValueError as e:
        logger.error(f"Validation error: {e}")
        return 1
    except Exception as e:
        logger.exception(f"Unexpected error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())

