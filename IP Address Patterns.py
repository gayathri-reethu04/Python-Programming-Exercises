import re
ip_pattern=re.compile(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}")
log_lines=["Request from 192.45.700.999","Blocked 1.10.100.78","Ok 1.10.1090.1607"]
for line in log_lines:
    match=ip_pattern.search(line)
    if match:
        print(match.group())
