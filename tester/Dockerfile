FROM debian:bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    nmap \
    curl \
    wget \
    whois \
    dnsutils \
    iproute2 \
    iputils-ping \
    net-tools \
    netcat-openbsd \
    python3 \
    ca-certificates \
    file \
    jq \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /lab

CMD ["sleep", "infinity"]
