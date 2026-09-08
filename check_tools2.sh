#!/bin/bash
export PATH="/workspace/tools/node-v22.22.0-linux-x64/bin:$PATH"
echo "whoami: $(whoami)"
echo "pwd: $(pwd)"
echo "---"
echo "node: $(node --version)"
echo "=== 5.2 promptfoo ==="
promptfoo --version
echo "=== 5.4 opencode ==="
opencode --version