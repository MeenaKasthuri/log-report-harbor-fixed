#!/bin/bash

mkdir -p /logs/verifier

# Run pytest with the CTRF plugin to export standard JSON metrics
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA

# Report the final binary reward cleanly into the correct Harbor path
if [ $? -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi