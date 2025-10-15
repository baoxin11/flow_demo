#===============================================================================
# Description: Main Python script for flow demo
# Revision: 1.1
#===============================================================================
import argparse
import sys

def parse_args():
    """
    Parses command-line arguments.

    :return: An object containing the parsed arguments.
    """
    parser = argparse.ArgumentParser(
        description="A demonstration script for a workflow.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        '-cfy', '--config-file',
        dest='config_file',
        required=True,
        help="Path to the configuration YAML file. (e.g., config.yml)"
    )
    parser.add_argument(
        '-step', '--step',
        dest='step',
        required=True,
        choices=['prep', 'run', 'audit', 'release'],
        help="The step to execute:\n"
             "  prep    - Preparation step\n"
             "  run     - Run step\n"
             "  audit   - Audit step\n"
             "  release - Release step"
    )
    return parser.parse_args()

def main():
    """Main function to drive the script."""
    args = parse_args()

    print(f"Configuration file specified: {args.config_file}")
    print(f"Executing step: '{args.step}'")

    # You can add your logic for each step below
    # For example:
    # if args.step == 'prep':
    #     run_preparation(args.config_file)

if __name__ == "__main__":
    main()
