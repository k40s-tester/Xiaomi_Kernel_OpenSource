#!/usr/bin/env python3
import sys
import re

def patch_prints(filepath):
    with open(filepath, 'r') as f:
        lines = f.readlines()
    
    patched = []
    for line in lines:
        # Match print statements without parentheses
        if re.match(r'^\s*print\s+"', line) and not re.match(r'^\s*print\s*\(', line):
            # Convert print "..." to print("...")
            line = re.sub(r'print\s+(.*)', r'print(\1)', line.rstrip()) + '\n'
        patched.append(line)
    
    with open(filepath, 'w') as f:
        f.writelines(patched)
    print(f"Patched {filepath}")

if __name__ == '__main__':
    patch_prints(sys.argv[1])
