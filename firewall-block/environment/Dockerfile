FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

WORKDIR /app

USER root

RUN apt-get update && apt-get install -y \
    bash \
    iptables \
    iproute2 \
    net-tools \
    procps \
    && rm -rf /var/lib/apt/lists/*
