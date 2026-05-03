FROM ubuntu:22.04

RUN apt-get update && apt-get install -y \
    bash \
    coreutils \
    grep \
    gawk \
    sed \
    findutils \
    tmux \
    asciinema \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app

RUN mkdir -p /var/log /logs/verifier /logs/agent /tmp

RUN printf '%s\n' \
'Apr 15 10:11:22 server sshd[1234]: Failed password for invalid user admin from 192.168.1.25 port 51422 ssh2' \
'Apr 15 10:11:24 server sshd[1235]: Failed password for root from 10.0.0.8 port 41321 ssh2' \
'Apr 15 10:11:26 server sshd[1236]: Failed password for invalid user test from 192.168.1.25 port 51423 ssh2' \
'Apr 15 10:11:28 server sshd[1237]: Failed password for root from 10.0.0.8 port 41322 ssh2' \
'Apr 15 10:11:30 server sshd[1238]: Failed password for invalid user guest from 192.168.1.25 port 51424 ssh2' \
'Apr 15 10:11:32 server sshd[1239]: Failed password for root from 10.0.0.8 port 41323 ssh2' \
'Apr 15 10:11:34 server sshd[1240]: Failed password for invalid user oracle from 192.168.1.25 port 51425 ssh2' \
'Apr 15 10:11:36 server sshd[1241]: Failed password for root from 10.0.0.8 port 41324 ssh2' \
'Apr 15 10:11:38 server sshd[1242]: Failed password for invalid user postgres from 192.168.1.25 port 51426 ssh2' \
'Apr 15 10:11:40 server sshd[1243]: Failed password for root from 10.0.0.8 port 41325 ssh2' \
'Apr 15 10:11:42 server sshd[1244]: Failed password for invalid user backup from 192.168.1.25 port 51427 ssh2' \
'Apr 15 10:11:44 server sshd[1245]: Failed password for invalid user pi from 172.16.0.3 port 60111 ssh2' \
'Apr 15 10:11:46 server sshd[1246]: Failed password for invalid user pi from 172.16.0.3 port 60112 ssh2' \
'Apr 15 10:11:48 server sshd[1247]: Failed password for invalid user pi from 172.16.0.3 port 60113 ssh2' \
'Apr 15 10:11:50 server sshd[1248]: Accepted password for samir from 192.168.1.77 port 55211 ssh2' \
'Apr 15 10:11:52 server sshd[1249]: Connection closed by authenticating user root 8.8.8.8 port 49999 [preauth]' \
> /var/log/auth.log