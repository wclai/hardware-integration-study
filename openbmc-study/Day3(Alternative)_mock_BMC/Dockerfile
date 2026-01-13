# Use Ubuntu 22.04 as the base image
FROM ubuntu:22.04

# Avoid interactive prompts during installation
ENV DEBIAN_FRONTEND=noninteractive

# Install dbus, systemd and Python
RUN apt-get update && apt-get install -y \
    dbus \
    systemd \
    iproute2 \
    python3 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Create mock API data
RUN mkdir -p /app/mock-api/systems/system1
RUN echo '{"@odata.id": "/redfish/v1/Systems/system1", "Name": "OpenBMC-PM-Lab", "Status": {"Health": "OK"}}' > /app/mock-api/systems/system1/index.json

EXPOSE 8000

# Start the mock API server
CMD ["python3", "-m", "http.server", "8000"]