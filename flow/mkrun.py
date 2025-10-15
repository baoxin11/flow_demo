#===============================================================================
# Description: Main Python script for flow demo
# Revision: 1.0
#===============================================================================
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
        description="Demo flow",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        '-cfg', '--config',
        dest='config_file',
        required=True,
        help="Path to the demo flow config YAML file. (e.g., config.yml)"
    )
    parser.add_argument(
        '-step', '--step',
        dest='step',
        required=True,
        choices=['prep', 'run', 'audit', 'release'],
        help="The step to execute:\n"
             "  prep    - Flow preparation step\n"
             "  run     - Run step\n"
             "  audit   - Audit step\n"
             "  release - Release step"
    )
    return parser.parse_args()

def main():
    """
    Main function to drive the script.
    """
    args = parse_args()
    print(f"Config : {args.config_file}")
    print(f"Step   : {args.step}")

if __name__ == "__main__":
    main()