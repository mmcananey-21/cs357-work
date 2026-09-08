#!/bin/bash
echo "=== 5.2 promptfoo ==="
promptfoo --version
echo "=== 5.3 spacy ==="
python3 -c "import spacy; nlp = spacy.load('en_core_web_sm'); print('spacy OK:', nlp('Agents plan and act.')[0].pos_)"
echo "=== 5.4 opencode ==="
opencode --version
echo "=== herdr (optional) ==="
herdr --version