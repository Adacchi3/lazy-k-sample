FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    g++ \
    git \
    make \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Lazy K インタープリタをソースからビルド
RUN git clone https://github.com/msullivan/LazyK.git /tmp/LazyK \
    && cd /tmp/LazyK \
    && g++ -O2 -o /usr/local/bin/lazy lazy.cpp \
    && rm -rf /tmp/LazyK

WORKDIR /workspace

CMD ["/bin/bash"]
