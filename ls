#!/bin/bash
# Override ls command

if [[ "$1" == "-la" ]]; then
    python3 "/home/jaydee/Desktop/ls -la/ls_la_python.py"
else
    /usr/bin/ls "$@"
fi
