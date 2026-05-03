FROM ubuntu:24.04

RUN apt-get update && apt-get install -y \
    python3 \
    tmux \
    bash \
    coreutils \
    findutils \
    grep \
    sed \
    gawk \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY data/raw /app/raw
COPY setup_data.py /app/setup_data.py
RUN pip3 install --break-system-packages scikit-learn numpy pandas
RUN mkdir -p /app/test /app/train /tests
RUN python3 /app/setup_data.py
RUN rm -rf /app/raw

CMD ["/bin/bash"]