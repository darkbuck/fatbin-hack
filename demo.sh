#!/bin/bash

set -x
# Extract object files from the archive.
ar xv /usr/local/cuda/lib64/libcudadevrt.a
# Dump all elf/ptx
cuobjdump -xelf all cuda_device_runtime.o
cuobjdump -xptx all cuda_device_runtime.o
stat -c "%s %n" -- cuda_device_runtime.*
# Analyze the fatbin
python3 hack.py cuda_device_runtime.o
xxd entry.1 | head
xxd data.1 | head
xxd entry.15 | head
xxd data.15 | head
