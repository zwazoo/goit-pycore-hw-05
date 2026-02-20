'''
Return logs stats based on file with ability to check details for specific log level.
'''

import sys
from pathlib import Path
from datetime import datetime
from collections import Counter
from colorama import Fore, Style

def parse_log_line(line: str) -> dict:
    """
    Parses a log line into a dictionary containing:
    timestamp, level, and message.
    Returns empty dict if format is invalid.
    """

    line_parts = line.split(" ", 3)

    if len(line_parts) < 3:
        return {}
    
    timestamp_date, timestamp_time, level, message = line_parts
    message = message.strip()
    timestamp_str = f"{timestamp_date} {timestamp_time}"

    try:
        timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return {}
    
    return {"timestamp": timestamp, "level": level.upper(), "message": message}

def load_logs(file_path: str) -> list:
    """Loads and parses log file."""
    parsed_logs = []
    try:
        with open(file_path, "r") as f:
            for line in f:
                parsed_log = parse_log_line(line.strip())
                if parsed_log:
                    parsed_logs.append(parsed_log)
    except FileNotFoundError:
        print(f"{Fore.RED}Error: File not found{Style.RESET_ALL}")
    except IOError:
        print(f"{Fore.RED}Error: An error occurred while reading the file{Style.RESET_ALL}")

    return parsed_logs

def filter_logs_by_level(logs: list, level: str) -> list:
    """Returns logs filtered by level."""
    return [log for log in logs if log.get("level") == level]

def count_logs_by_level(logs: list) -> dict:
    """Counts logs by level."""
    stats = Counter(log.get("level") for log in logs)
    return dict(stats)

def display_log_counts(counts: dict):
    """Displays log statistics in table format."""
    if not counts:
        return
    
    # Calculate column widths
    level_width = len("Log Level")
    count_width = len("Counts")
    
    # Print header
    header = f"{Fore.GREEN}Log Level{Style.RESET_ALL}"  + " | " + f"{Fore.GREEN}Counts{Style.RESET_ALL}"
    print(header)
    print("-" * (level_width + count_width + 3))
    
    # Print rows
    for level, count in counts.items():
        if level == "ERROR":
            display_level = f"{Fore.RED}{level}{Style.RESET_ALL}"
        else:
            display_level = level

        padding = " " * (level_width - len(level))
        print(f"{display_level}{padding} | {count:<{count_width}}")

def main():
    # check for args
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <file_path> [log_level]")
        return
    
    file_path = Path(sys.argv[1])

    if not file_path.exists():
        print(f"{Fore.RED}Error: Path does not exist{Style.RESET_ALL}")
        return

    if not file_path.is_file():
        print(f"{Fore.RED}Error: The provided path is not a file.{Style.RESET_ALL}")
        return

    logs_list = load_logs(file_path)

    if not logs_list:
        print(f"{Fore.RED}No valid logs found in the file.{Style.RESET_ALL}")
        return
    
    # show table with stats
    counts = count_logs_by_level(logs_list)
    display_log_counts(counts)

    # show details for specific log level
    if len(sys.argv) == 3:
        log_level = sys.argv[2].upper()
        filtered_logs = filter_logs_by_level(logs_list, log_level)

        if not filtered_logs:
            print(f"{Fore.RED}No logs found for level: {log_level}{Style.RESET_ALL}")
        else:
            print(f"\n{Fore.BLUE}Logs for level: '{log_level}'{Style.RESET_ALL}")
            for log in filtered_logs:
                print(f"{log['timestamp']} - {log['message']}")

if __name__ == "__main__":
    main()