import re
line="2026-10-04 12:53:46 Error disk usage i sbaove 90% on /dev/sdal...."
pattern=r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (\w+) (.+)"
match=re.match(pattern,line)
if match:
    print("Date & time : ",match.group(1))
    print("String : ",match.group(2))
    print(match.group(3))
