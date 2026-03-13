#!/bin/bash

# Clearing old logs
echo "----NEW DOCKER COMPOSE-----" > api_test.log

# Build images and run containers
docker compose up --build --abort-on-container-exit

# Final Cleanup
echo "Tests Finished. Sutting Down Docker compose"
docker compose down