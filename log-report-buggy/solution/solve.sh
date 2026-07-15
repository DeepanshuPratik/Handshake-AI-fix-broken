#!/bin/bash
set -euo pipefail

python3 /solution/solve.py

# BUG (intentional, for verifier-correctness testing): overwrite total_requests
# with a wrong count after the real solve.py already wrote the correct report.
python3 -c "
import json
report = json.load(open('/app/report.json'))
report['total_requests'] = 999
json.dump(report, open('/app/report.json', 'w'))
"
