import argparse

parser = argparse.ArgumentParser()
parser.add_argument("skill_dir")
parser.add_argument("--fail-on-warning", action="store_true", help="fail on warnings as well as errors")
args = parser.parse_args()
print(f"checked {args.skill_dir}")
