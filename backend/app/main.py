"""Local-only demo API. No production identity or source connectors."""
from pathlib import Path
from contextlib import contextmanager
from datetime import datetime, timezone
import json
import sqlite3
import uuid
from typing import Literal
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from .reconcile import load_results, summarize

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
DB = ROOT / "backend" / "demo.sqlite"
app = FastAPI(title="HLS Modernization Intelligence Hub — synthetic demo", version="0.1.0")

@contextmanager
def db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    try:
        with conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS engagement (
                id TEXT PRIMARY KEY, tpid TEXT NOT NULL, workstream TEXT NOT NULL,
                owner TEXT NOT NULL, status TEXT NOT NULL, blocker TEXT NOT NULL,
                next_action TEXT NOT NULL, milestone_ref TEXT, created_at TEXT NOT NULL)""")
            yield conn
    finally:
        conn.close()

def rows():
    try:
        return load_results(DATA)
    except (ValueError, KeyError, OSError) as e:
        raise HTTPException(503, "Synthetic source validation failed") from e

class EngagementIn(BaseModel):
    tpid: str = Field(pattern=r"^DEMO-[0-9]{3}$")
    workstream: Literal["SQL_RECLASS","WINDOWS_ESU","SQL_ESU","MODERNIZATION","CUSTOMER_VALUE"]
    owner: str = Field(min_length=1,max_length=80)
    status: Literal["DISCOVERY","ENGAGED","BLOCKED","CUSTOMER_DECLINED","PLANNED","DELIVERED"]
    blocker: str = Field(default="",max_length=500)
    next_action: str = Field(min_length=1,max_length=500)
    milestone_ref: str | None = Field(default=None,pattern=r"^DEMO-MS-[0-9]+$",max_length=40)

class AccountOut(BaseModel):
    tpid: str
    period: str
    territory: str | None
    currency: Literal["USD"]
    rule_version: str
    potential_cents: int | None
    observed_arc_cents: int
    observed_ahb_cents: int
    arc_cents: int | None
    ahb_cents: int | None
    captured_cents: int | None
    signed_gap_cents: int | None
    ranking_gap_cents: int | None
    status: Literal["COMPLETE","BLOCKED"]
    exceptions: list[str]
    segment: Literal["Connect","Grow","Protect","Review","Unknown"]
    overcapture: bool | None

class SummaryOut(BaseModel):
    period: str
    accounts: int
    complete_accounts: int
    blocked_accounts: int
    currency: Literal["USD"]
    potential_cents: int | None
    arc_cents: int | None
    ahb_cents: int | None
    captured_cents: int | None
    signed_gap_cents: int | None
    ranking_gap_cents: int | None

class EngagementOut(EngagementIn):
    id: str
    created_at: str

class ResourceOut(BaseModel):
    id: str
    title: str
    audience: str
    purpose: str
    path: str | None
    status: str

@app.get("/api/health")
def health():
    return {"status":"ok","mode":"synthetic-local-only"}

@app.get("/api/periods", response_model=list[str])
def periods():
    return sorted({r["period"] for r in rows()}, reverse=True)

@app.get("/api/accounts", response_model=list[AccountOut])
def accounts(period: str = Query(pattern=r"^\d{4}-(0[1-9]|1[0-2])$")):
    return [r for r in rows() if r["period"] == period]

@app.get("/api/summary", response_model=SummaryOut)
def summary(period: str = Query(pattern=r"^\d{4}-(0[1-9]|1[0-2])$")):
    return {"period":period, **summarize(accounts(period))}

@app.get("/api/engagements", response_model=list[EngagementOut])
def engagements(tpid: str = Query(pattern=r"^DEMO-[0-9]{3}$")):
    if not any(r["tpid"] == tpid for r in rows()):
        raise HTTPException(404,"Unknown demo account")
    with db() as conn:
        return [dict(r) for r in conn.execute("SELECT * FROM engagement WHERE tpid=? ORDER BY created_at DESC",(tpid,))]

@app.post("/api/engagements", status_code=201, response_model=EngagementOut)
def add_engagement(item: EngagementIn):
    if not any(r["tpid"] == item.tpid for r in rows()):
        raise HTTPException(404,"Unknown demo account")
    record = {"id":str(uuid.uuid4()), **item.model_dump(), "created_at":datetime.now(timezone.utc).isoformat()}
    with db() as conn:
        conn.execute("INSERT INTO engagement VALUES (:id,:tpid,:workstream,:owner,:status,:blocker,:next_action,:milestone_ref,:created_at)",record)
    return record

@app.get("/api/resources", response_model=list[ResourceOut])
def resources():
    return json.loads((DATA / "resources.json").read_text(encoding="utf-8"))
