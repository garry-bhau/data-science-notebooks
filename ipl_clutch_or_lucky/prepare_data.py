"""Builds data/ipl_balls.parquet from Cricsheet's IPL match files (JSON).

You do NOT need this to run the notebook: the prepared file is already in data/.
Get the match files from https://cricsheet.org/downloads/ipl_json.zip and unzip them.
Usage:  python prepare_data.py path/to/json_folder
"""
import glob, json, sys
import pandas as pd

rows = []
for path in glob.glob(sys.argv[1] + "/**/*.json", recursive=True):
    with open(path, encoding="utf-8") as f:
        match = json.load(f)
    if not isinstance(match, dict) or "innings" not in match:
        continue
    info = match["info"]
    ids, result = info["registry"]["people"], info.get("outcome", {})
    base = {"match_id": path.replace("\\", "/").split("/")[-1][:-5], "date": info["dates"][0], "venue": info["venue"], "city": info.get("city"),
            "winner": result.get("winner"), "result": result.get("result", "win"), "method": result.get("method")}
    for n, inn in enumerate(match["innings"], 1):
        target = inn.get("target", {})
        for over in inn["overs"]:
            for i, b in enumerate(over["deliveries"]):
                extras = b.get("extras", {})
                out = [w for w in b.get("wickets", [])]
                rows.append({**base, "innings": n, "super_over": bool(inn.get("super_over", False)), "batting_team": inn["team"],
                             "target_runs": target.get("runs"), "target_overs": target.get("overs"), "over": over["over"] + 1, "delivery": i + 1,
                             "batter": b["batter"], "batter_id": ids[b["batter"]], "bowler": b["bowler"], "bowler_id": ids[b["bowler"]],
                             "runs_bat": b["runs"]["batter"], "runs_total": b["runs"]["total"],
                             "wide": "wides" in extras, "noball": "noballs" in extras,
                             "wicket_kind": out[0]["kind"] if out else None, "player_out": out[0]["player_out"] if out else None, "n_wickets": len(out)})
d = pd.DataFrame(rows)
d["date"] = pd.to_datetime(d.date)
d["target_overs"] = pd.to_numeric(d.target_overs)
d = d.sort_values(["date", "match_id", "innings", "over", "delivery"]).reset_index(drop=True)
d.to_parquet("data/ipl_balls.parquet", compression="zstd", index=False)
print(d.shape, d.match_id.nunique())
