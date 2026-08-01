"""Eval shim for the verification script (imports router from code/)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from evaluation.main import evaluate

def run_eval(dataset: str) -> dict:
    return evaluate(dataset)
