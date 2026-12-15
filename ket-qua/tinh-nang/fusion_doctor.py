"""Fusion Doctor: Camera traffic-light grid, parked/moving diagnosis, CUSUM & angle/lag estimator.

Usage (from repo root):
  python ket-qua/tinh-nang/fusion_doctor.py --pack data --flags-dir ket-qua --out ket-qua/tinh-nang/fusion_doctor_report.html
"""
import argparse
import csv
import html
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from day27_geometry import project_box, rotate_camera, velo_to_cam  # noqa: E402
from fusion_checks_l2 import DEFAULTS, load_context  # noqa: E402


def estimate_yaw_offset(ctx, cam, frames):
    """Sweep camera yaw in [-2.0, +2.0] deg on parked tracks to minimize projection residual."""
    K = ctx["calib"]["intrinsic"][cam]
    size = ctx["calib"]["image_size"]
    best_deg, best_med = 0.0, 1e9
    for deg in np.linspace(-2.0, 2.0, 81):
        errs = []
        for f in frames:
            mount = rotate_camera(ctx["calib"]["cam_to_velo_by_frame"][cam][f], float(deg))
            E = velo_to_cam(mount)
            dets = ctx["dets"][f].get(cam) or []
            if not dets:
                continue
            d_arr = np.array(dets)
            centres = (d_arr[:, :2] + d_arr[:, 2:]) / 2
            for obj in ctx["labels"][f]["objects"]:
                if ctx["speeds"][obj["track_id"]] > ctx["th"]["moving_speed_ms"]:
                    continue
                box = project_box(obj, K, E, size)
                if box is None:
                    continue
                c = np.array([(box[0] + box[2]) / 2, (box[1] + box[3]) / 2])
                if 0 <= c[0] <= size[0] and 0 <= c[1] <= size[1]:
                    dist = float(np.linalg.norm(centres - c, axis=1).min())
                    if dist <= ctx["th"]["match_gate_px"]:
                        errs.append(dist)
        if errs and np.median(errs) < best_med:
            best_med = float(np.median(errs))
            best_deg = float(deg)
    return best_deg, best_med


def estimate_time_lag(ctx, cam):
    """Sweep dt in [-0.5, +0.5] s on moving tracks to minimize projection residual."""
    K = ctx["calib"]["intrinsic"][cam]
    size = ctx["calib"]["image_size"]
    best_dt, best_med = 0.0, 1e9
    for dt in np.linspace(-0.5, 0.5, 101):
        errs = []
        for tid, rows in ctx["tracks"].items():
            if ctx["speeds"][tid] <= ctx["th"]["moving_speed_ms"]:
                continue
            for a, b in zip(rows, rows[1:]):
                if b["frame"] != a["frame"] + 1:
                    continue
                dt_f = max(b["t"] - a["t"], 1e-6)
                vx = (b["x"] - a["x"]) / dt_f
                vy = (b["y"] - a["y"]) / dt_f
                shifted = {**a, "x": a["x"] + vx * dt, "y": a["y"] + vy * dt}
                E = velo_to_cam(ctx["calib"]["cam_to_velo_by_frame"][cam][a["frame"]])
                box = project_box(shifted, K, E, size)
                if box is None:
                    continue
                c = np.array([(box[0] + box[2]) / 2, (box[1] + box[3]) / 2])
                dets = ctx["dets"][a["frame"]].get(cam) or []
                if not dets:
                    continue
                d_arr = np.array(dets)
                dist = float(np.linalg.norm((d_arr[:, :2] + d_arr[:, 2:]) / 2 - c, axis=1).min())
                if dist <= ctx["th"]["match_gate_px"]:
                    errs.append(dist)
        if errs and np.median(errs) < best_med:
            best_med = float(np.median(errs))
            best_dt = float(dt)
    return best_dt, best_med


def analyze_sequence(seq_dir, flags_path):
    ctx = load_context(seq_dir, DEFAULTS)
    cams = sorted(ctx["calib"]["intrinsic"])
    cam_summary = []
    grid_rows = {}
    for cam in cams:
        parked = [r["px"] for r in ctx["residuals"] if r["cam"] == cam and not r["moving"]]
        moving = [r["px"] for r in ctx["residuals"] if r["cam"] == cam and r["moving"]]
        p_med = float(np.median(parked)) if parked else 0.0
        m_med = float(np.median(moving)) if moving else 0.0
        xs = np.array([ctx["speeds"][r["track_id"]] for r in ctx["residuals"] if r["cam"] == cam])
        ys = np.array([r["px"] for r in ctx["residuals"] if r["cam"] == cam])
        slope, intercept = (float(v) for v in np.polyfit(xs, ys, 1)) if len(xs) >= 2 else (0.0, 0.0)

        # CUSUM (k=4.0 px, h=15.0 px)
        s_val, first_cross = 0.0, None
        frame_meds = {}
        for f in range(len(ctx["labels"])):
            vals = [r["px"] for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == f]
            if vals:
                med = float(np.median(vals))
                frame_meds[f] = med
                s_val = max(0.0, s_val + (med - 4.0))
                if s_val > 15.0 and first_cross is None:
                    first_cross = f
        grid_rows[cam] = frame_meds

        diag = "Clean"
        extra = "-"
        if first_cross is not None:
            bad_frames = list(range(first_cross, len(ctx["labels"])))
            deg_est, post_med = estimate_yaw_offset(ctx, cam, bad_frames)
            diag = f"Calibration step @ f{first_cross}"
            extra = f"est_yaw={deg_est:+.2f} deg -> residual {post_med:.2f} px"
        elif m_med - p_med > 5.0 or slope > 0.5:
            dt_est, post_med = estimate_time_lag(ctx, cam)
            diag = "Time-sync offset"
            extra = f"est_dt={dt_est*1000:+.0f} ms -> residual {post_med:.2f} px"

        cam_summary.append({
            "cam": cam, "parked_med": p_med, "moving_med": m_med,
            "diff": m_med - p_med, "slope": slope, "intercept": intercept,
            "cusum_frame": first_cross, "diag": diag, "extra": extra,
        })

    # Count distinct flagged frames vs total 20 frames
    flagged_frames = set()
    flag_count = 0
    if flags_path and flags_path.is_file():
        with flags_path.open(newline="", encoding="utf-8-sig") as handle:
            for row in csv.DictReader(handle):
                flag_count += 1
                f0, f1 = int(row["frame_from"]), int(row["frame_to"])
                flagged_frames.add(f0)
                if f1 > f0:
                    flagged_frames.add(f1)
    return ctx["seq"], len(ctx["labels"]), cams, cam_summary, grid_rows, flag_count, sorted(flagged_frames)


def render_html(results, out_path):
    sections = []
    for seq, n_frames, cams, summary, grid, flag_count, key_frames in results:
        rows_html = "".join(
            f"<tr><td>{r['cam']}</td><td>{r['parked_med']:.2f}</td><td>{r['moving_med']:.2f}</td>"
            f"<td>{r['diff']:+.2f}</td><td>{r['slope']:+.3f}</td><td>{r['intercept']:.2f}</td>"
            f"<td>{r['cusum_frame'] if r['cusum_frame'] is not None else '-'}</td>"
            f"<td><b>{html.escape(r['diag'])}</b></td><td>{html.escape(r['extra'])}</td></tr>"
            for r in summary
        )
        hdr = "".join(f"<th>f{f:02d}</th>" for f in range(n_frames))
        grid_html = ""
        for cam in cams:
            cells = ""
            for f in range(n_frames):
                v = grid[cam].get(f)
                if v is None:
                    cells += "<td>-</td>"
                else:
                    cls = "red" if v > 8.7 else ("yel" if v > 4.5 else "grn")
                    cells += f"<td class='{cls}'>{v:.1f}</td>"
            grid_html += f"<tr><th>{cam}</th>{cells}</tr>"
        sections.append(f"""
        <section>
          <h2>{html.escape(seq)} · Flags={flag_count} · Key frames to inspect={len(key_frames)}/{n_frames} ({key_frames})</h2>
          <table>
            <thead><tr><th>Cam</th><th>Parked med (px)</th><th>Moving med (px)</th><th>Diff</th>
            <th>Slope a</th><th>Intercept b</th><th>CUSUM f</th><th>Diagnosis</th><th>Correction estimate</th></tr></thead>
            <tbody>{rows_html}</tbody>
          </table>
          <h3>Traffic-light grid (median residual px per frame; &gt;8.7 px = &gt;0.5 deg)</h3>
          <table class='grid'><thead><tr><th>Cam</th>{hdr}</tr></thead><tbody>{grid_html}</tbody></table>
        </section>""")

    doc = f"""<!doctype html><html lang='vi'><head><meta charset='utf-8'>
    <title>Fusion Doctor Report</title>
    <style>
      body{{font-family:system-ui,sans-serif;margin:24px;color:#1d2939}}
      table{{border-collapse:collapse;width:100%;margin:10px 0 18px;font-size:13px}}
      th,td{{border:1px solid #d0d5dd;padding:5px 7px;text-align:center}}
      th{{background:#f2f4f7}}
      .grn{{background:#d1fadf}} .yel{{background:#fef0c7}} .red{{background:#fee4e2;font-weight:700}}
    </style></head><body>
    <h1>Fusion Doctor · Camera–LiDAR Diagnostic Dashboard (seq 01–04)</h1>
    {''.join(sections)}</body></html>"""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(doc, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pack", type=Path, default=ROOT / "data")
    parser.add_argument("--flags-dir", type=Path, default=ROOT / "ket-qua")
    parser.add_argument("--out", type=Path, default=ROOT / "ket-qua/tinh-nang/fusion_doctor_report.html")
    args = parser.parse_args()

    seqs = sorted(p for p in args.pack.glob("sequence_0*") if p.is_dir() and p.name != "sequence_05")
    results = []
    for seq_dir in seqs:
        fpath = args.flags_dir / f"flags_{seq_dir.name[-2:]}.csv"
        res = analyze_sequence(seq_dir, fpath)
        results.append(res)
        seq, n_frames, _, summary, _, flag_count, key_frames = res
        print(f"[{seq}] flags={flag_count}, key_frames={len(key_frames)}/{n_frames} {key_frames}")
        for r in summary:
            if r["diag"] != "Clean":
                print(f"  -> {r['cam']}: {r['diag']} | {r['extra']}")
    render_html(results, args.out)
    print(f"Report written -> {args.out}")


if __name__ == "__main__":
    main()
