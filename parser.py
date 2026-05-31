import re

log_pattern = r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (\w+) (.*)"

def parse_log(line):
    
    match = re.match(log_pattern, line)

    if match:
        timestamp = match.group(1)
        level = match.group(2)
        message = match.group(3)

        return timestamp, level, message

    return None