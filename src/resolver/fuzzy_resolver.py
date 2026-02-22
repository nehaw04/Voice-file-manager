# src/resolver/fuzzy_resolver.py
"""
Resolve spoken filenames/aliases to actual filesystem paths using RapidFuzz.
By default searches under a set of allowed base directories (configurable).
"""

import os
from rapidfuzz import fuzz, process
from typing import List, Tuple

DEFAULT_BASE_DIRS = [os.path.expanduser("~")]  # restrict search to user home by default
MAX_CANDIDATES = 10

def list_files_under(basedirs, max_files=5000):
    """
    Walk basedirs shallowly (configurable). Returns list of absolute file paths.
    Be careful with deep recursion — limit total files.
    """
    paths = []
    for base in basedirs:
        for root, dirs, files in os.walk(base):
            for f in files:
                paths.append(os.path.join(root, f))
                if len(paths) >= max_files:
                    return paths
    return paths

def resolve(query: str, basedirs=None, max_candidates=5) -> List[Tuple[str, int]]:
    """
    Return list of (path, score) sorted descending.
    """
    if basedirs is None:
        basedirs = DEFAULT_BASE_DIRS
    pool = list_files_under(basedirs, max_files=2000)
    if not pool:
        return []

    # compare query to filename only (not full path) first
    names = [os.path.basename(p) for p in pool]
    # use process.extract to get top matches by token_set_ratio
    matches = process.extract(query, names, scorer=fuzz.token_set_ratio, limit=max_candidates)
    # matches: list of (name, score, idx) where idx maps to pool
    results = []
    for name, score, idx in matches:
        results.append((pool[idx], int(score)))
    return results