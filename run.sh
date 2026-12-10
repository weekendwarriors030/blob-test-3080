#!/bin/bash

for ((i=${1:-1}; ; i++)); do
  git switch main
  python3 log.py
  branch="log/log-$i"
  git switch -c "$branch"
  git add -A -- logs
  git commit -m "commit $i"
  git push -u origin HEAD
  az repos pr create \
    --source-branch "$branch" \
    --target-branch main \
    --title "Generated log $i" \
    --description "Generated log file for load testing."
  sleep 2
done

