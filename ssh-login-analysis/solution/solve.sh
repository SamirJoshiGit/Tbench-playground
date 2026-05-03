#!/usr/bin/env bash
set -euo pipefail

grep "Failed password" /var/log/auth.log \
  | awk '{
      for (i = 1; i <= NF; i++) {
        if ($i == "from") {
          print $(i+1)
        }
      }
    }' \
  | sort \
  | uniq -c \
  | awk '$1 > 5 {print $2}' \
  | sort \
  > /tmp/blocked_ips.txt