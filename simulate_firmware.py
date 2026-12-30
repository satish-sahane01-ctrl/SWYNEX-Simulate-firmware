import csv, math, sys
from pathlib import Path
from datetime import datetime
FIELDS=["sample_id","timestamp","sensor","value","threshold","status"]
SENSORS={"voltage","current","temperature"}
STATUSES={"open","pending","closed"}
def read_records(path):
    p=Path(path)
    if not p.exists(): raise ValueError(f"Input file not found: {p}")
    with p.open(newline="",encoding="utf-8-sig") as f:
        r=csv.DictReader(f)
        if not r.fieldnames: raise ValueError("Input is empty or has no header")
        missing=[x for x in FIELDS if x not in r.fieldnames]
        if missing: raise ValueError("Missing columns: "+", ".join(missing))
        rows=list(r)
    if not rows: raise ValueError("Input has a header but no data records")
    return rows
def simulate(rows):
    result=[]
    for n,row in enumerate(rows,2):
        for f in FIELDS:
            if not row.get(f) or not row[f].strip(): raise ValueError(f"Row {n}: missing field {f}")
        sensor=row["sensor"].lower(); status=row["status"].lower()
        if sensor not in SENSORS: raise ValueError(f"Row {n}: unsupported sensor {sensor}")
        if status not in STATUSES: raise ValueError(f"Row {n}: unsupported status {status}")
        try:
            datetime.fromisoformat(row["timestamp"].replace("Z","+00:00"))
            value=float(row["value"]); threshold=float(row["threshold"])
            if not math.isfinite(value) or not math.isfinite(threshold): raise ValueError
        except ValueError: raise ValueError(f"Row {n}: invalid timestamp or numeric value/threshold")
        state="ALERT" if value>threshold else "NORMAL" # documented task assumption
        result.append({"sample_id":row["sample_id"],"timestamp":row["timestamp"],"sensor":sensor,"simulated_read":value,"threshold":threshold,"threshold_state":state,"source_status":status})
    return result
def main():
    if len(sys.argv)!=3: print("Usage: python simulate_firmware.py input.csv output.csv"); sys.exit(2)
    try:
        rows=simulate(read_records(sys.argv[1])); p=Path(sys.argv[2]); p.parent.mkdir(parents=True,exist_ok=True)
        with p.open("w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
        print(f"Simulated reads: {len(rows)}")
        print("NORMAL:",sum(x["threshold_state"]=="NORMAL" for x in rows))
        print("ALERT:",sum(x["threshold_state"]=="ALERT" for x in rows))
        print("Output written to:",p); print("RESULT: PASS")
    except ValueError as e: print("RESULT: REJECTED\n"+str(e)); sys.exit(1)
if __name__=="__main__": main()
