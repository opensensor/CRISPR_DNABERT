# Stub for the upstream's dnabert2 path.
#
# `run_preprocess.py` imports this unconditionally but never calls into
# it on the DNABERT (no-2) code path. The upstream commit that should
# have shipped the real module never materialised in
# opensensor/CRISPR_DNABERT@bfbeb81e; this stub keeps the import
# resolvable without changing behaviour for the no-2 path we care about.
#
# If a future code path actually invokes anything here, the AttributeError
# will be loud and obvious — we deliberately do NOT shim functions
# silently.
