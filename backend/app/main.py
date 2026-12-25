import json, uuid
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from .schemas import AnalysisRequest, CaseCreate
from .engine.scoring import analyze
from .engine.rules import WEIGHTS, RULESET_VERSION
from .db import Base, engine, SessionLocal, CaseRecord

Base.metadata.create_all(bind=engine)
app = FastAPI(title="ASTROSENSE Career Signature Intelligence API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=False, allow_methods=["*"], allow_headers=["*"])

@app.get("/api/health")
def health(): return {"status":"ok", "ruleset_version":RULESET_VERSION}

@app.get("/api/rules")
def rules(): return {"version":RULESET_VERSION, "weights":WEIGHTS, "notes":"Proposed research weights; not classical fixed rules."}

@app.post("/api/analyze")
def run_analysis(request: AnalysisRequest):
    return analyze(request.model_dump())

@app.post("/api/cases")
def save_case(request: CaseCreate):
    data = request.model_dump()
    case_id = str(uuid.uuid4())
    with SessionLocal() as db:
        db.add(CaseRecord(id=case_id, case_name=request.case_name, payload_json=json.dumps(data)))
        db.commit()
    return {"id":case_id, "case_name":request.case_name, "analysis":analyze(data)}

@app.get("/api/cases")
def list_cases():
    with SessionLocal() as db:
        rows = db.scalars(select(CaseRecord).order_by(CaseRecord.created_at.desc())).all()
        return [{"id":r.id,"case_name":r.case_name,"created_at":str(r.created_at)} for r in rows]

@app.get("/api/cases/{case_id}")
def get_case(case_id: str):
    with SessionLocal() as db:
        row = db.get(CaseRecord, case_id)
        if not row: raise HTTPException(404, "Case not found")
        payload = json.loads(row.payload_json)
        return {"id":row.id,"payload":payload,"analysis":analyze(payload)}
