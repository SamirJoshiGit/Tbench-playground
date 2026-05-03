Your goal is to identify suspicious IP addresses responsible for repeated failed SSH login attempts.

The authentication log is located at:

`/var/log/auth.log`

A suspicious IP is any IP address that appears in more than 5 log lines containing the phrase:

`Failed password`

Extract all such IP addresses and write them to:

`/tmp/blocked_ips.txt`

Requirements:
1. Write one IP address per line.
2. Sort the IP addresses in ascending lexicographic order.
3. Do not include counts or extra text.
4. If no IP addresses meet the threshold, create the file as an empty file.

Only the contents of `/tmp/blocked_ips.txt` will be graded.