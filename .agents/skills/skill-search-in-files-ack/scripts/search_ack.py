import sys
import argparse
from python_ack.ack import ack

def main():
    parser = argparse.ArgumentParser(description='Fast file search using python-ack')
    parser.add_argument('pattern', help='Pattern to search for')
    parser.add_argument('directory', nargs='?', default='.', help='Directory to search (default: .)')
    parser.add_argument('-x', '--exclude-path', action='append', help='Exclude paths matching pattern')
    parser.add_argument('-s', '--exclude-search', action='append', help='Exclude results matching pattern')
    parser.add_argument('-n', '--num-processes', type=int, default=4, help='Number of processes to use')
    parser.add_argument('--statistics', action='store_true', help='Print execution statistics')

    args = parser.parse_args()

    # Configure ack
    instance = ack(
        path=args.directory,
        regexp=args.pattern,
        num_processes=args.num_processes,
        exclude_paths_regexp=args.exclude_path or [],
        exclude_regexp=args.exclude_search or [],
        use_ansi_colors=False,  # Agent friendly
        follow_links=False
    )

    try:
        instance.process_folders()
        instance.print_result()
        
        if args.statistics:
            duration = instance.get_duration()
            if duration is not None:
                print(f"\nComplete in {duration}ms.")
    except Exception as e:
        print(f"Error during search: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
