#!/bin/bash
set -e

iptables -A INPUT -p tcp --dport 8080 -j DROP