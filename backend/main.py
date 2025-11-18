from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from reconciliation_engine import run_reconciliation
from ai_explanation import generate_ai_for_issues
import json

app = FastAPI()

# ---------------------------------------------------------
# CORS
# ---------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------
# GLOBAL STORAGE
# ---------------------------------------------------------
issues_cache = []          # latest unresolved issues
resolved_ids = set()       # memory-based resolved list


# ---------------------------------------------------------
# GET ALL ISSUES (UNRESOLVED ONLY)
# ---------------------------------------------------------
@app.get("/issues")
def get_issues():
    filtered = [i for i in issues_cache if i["trade_id"] not in resolved_ids]
    return {"issues": filtered}


# ---------------------------------------------------------
# RUN RECONCILIATION
# ---------------------------------------------------------
@app.post("/reconcile")
def reconcile():
    global issues_cache

    raw_issues = run_reconciliation()

    # remove resolved rows
    issues_cache = [i for i in raw_issues if i["trade_id"] not in resolved_ids]

    return {"issues": issues_cache}


# ---------------------------------------------------------
# GENERATE AI EXPLANATIONS (BATCH)
# ---------------------------------------------------------
@app.post("/explain")
def explain():
    global issues_cache

    unresolved = [i for i in issues_cache if i["trade_id"] not in resolved_ids]

    ai_output = generate_ai_for_issues(unresolved)

    # merge AI results back into issues list
    for issue, ai in zip(unresolved, ai_output):
        issue["ai_cause"] = ai["cause"]
        issue["ai_action"] = ai["action"]

    return {"issues": unresolved}


# ---------------------------------------------------------
# RESOLVE ISSUE
# ---------------------------------------------------------
@app.post("/resolve/{trade_id}")
def resolve_issue(trade_id: int):
    resolved_ids.add(trade_id)

    # auto-remove from cache
    global issues_cache
    issues_cache = [i for i in issues_cache if i["trade_id"] != trade_id]

    return {"status": "resolved"}
