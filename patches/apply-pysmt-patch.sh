#!/usr/bin/env bash
# Apply the pysmt msat nonlinear-multiplication patch to the currently active
# Python environment's installed pysmt. Idempotent: skips if already applied.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PATCH="$HERE/pysmt-msat-nonlinear.patch"

SITE="$(python -c 'import pysmt, os; print(os.path.dirname(os.path.dirname(pysmt.__file__)))')"
TARGET="$SITE/pysmt/solvers/msat.py"

if grep -q 'MathSAT supports nonlinear' "$TARGET"; then
    echo "Already patched: $TARGET"
    exit 0
fi

# --forward makes re-runs safe; -p1 strips the a/ b/ prefixes.
patch -p1 --forward -d "$SITE" < "$PATCH"
echo "Patched: $TARGET"
