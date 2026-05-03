FROM python:3.11-slim

WORKDIR /app

# Basic utilities that are often useful for agents
RUN apt-get update && apt-get install -y --no-install-recommends \
    bash \
    coreutils \
    grep \
    sed \
    gawk \
    findutils \
    procps \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Install common Python packages for this task
RUN pip install --no-cache-dir \
    pandas \
    scikit-learn \
    numpy

# Copy dataset into the paths referenced by instruction.md and tests
RUN mkdir -p /app/data
COPY data/emails_unlabelled.csv /app/data/emails_unlabelled.csv
COPY data/emails_labelled.csv /app/data/emails_labelled.csv

# Default shell
CMD ["/bin/bash"]