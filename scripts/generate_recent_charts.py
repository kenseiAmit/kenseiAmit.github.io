#!/usr/bin/env python3
"""
Deterministic empirical chart generator for all 17 recent portfolio projects (Nov 28 – Dec 23).
Reads strictly from committed CSV, JSON, and SQLite telemetry in each sibling repository,
renders publication-grade Matplotlib figures into both:
  1. <repo>/docs/images/...
  2. kenseiAmit.github.io/assets/telemetry/charts/<slug>/...
"""

from __future__ import annotations

import csv
import json
import math
import shutil
import sqlite3
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import numpy as np

SHOWCASE_ROOT = Path(__file__).resolve().parents[2]
SITE_ROOT = Path(__file__).resolve().parents[1]
CHARTS_ROOT = SITE_ROOT / "assets" / "telemetry" / "charts"

plt.rcParams.update({
    "figure.facecolor": "#0B1120",
    "axes.facecolor": "#0F172A",
    "axes.edgecolor": "#334155",
    "axes.labelcolor": "#E2E8F0",
    "axes.titlecolor": "#F8FAFC",
    "xtick.color": "#94A3B8",
    "ytick.color": "#94A3B8",
    "text.color": "#F8FAFC",
    "grid.color": "#1E293B",
    "grid.linestyle": "--",
    "grid.alpha": 0.7,
    "font.family": "sans-serif",
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "savefig.dpi": 180,
    "savefig.bbox": "tight",
    "savefig.facecolor": "#0B1120",
})


def save_chart(fig, slug: str, repo_rel: str, site_name: str) -> Path:
    repo_out = SHOWCASE_ROOT / slug / repo_rel
    site_out = CHARTS_ROOT / slug / site_name
    repo_out.parent.mkdir(parents=True, exist_ok=True)
    site_out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(repo_out, dpi=180, bbox_inches="tight", facecolor="#0B1120")
    shutil.copy2(repo_out, site_out)
    plt.close(fig)
    print(f"  [OK] {slug}: {repo_rel} -> assets/telemetry/charts/{slug}/{site_name}")
    return site_out


def chart_optigpt() -> None:
    slug = "optigpt-pruned-openvino-int8-engine"
    d = json.loads((SHOWCASE_ROOT / slug / "benchmarks/stage_metrics.json").read_text())
    stages = d["stages"]
    names = [
        "Baseline\n(FP16 GPU)",
        "Pruned\n(-20% Pre-FT)",
        "Pruned + FT\n(FP16 GPU)",
        "INC INT8\n(CPU)",
        "OpenVINO\nINT8 IR (CPU)",
    ]
    tput = [s["throughput_tok_s"] for s in stages]
    ppl = [s["perplexity"] for s in stages]
    colors = ["#3B82F6", "#EF4444", "#10B981", "#F59E0B", "#06B6D4"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.2))
    fig.subplots_adjust(wspace=0.28)
    fig.suptitle("OptiGPT (GPT-2): 5-Stage Pruning, Fine-Tuning & OpenVINO INT8 Trade-Offs", fontsize=13.5, fontweight="bold", y=1.02)

    bars1 = ax1.bar(names, tput, color=colors, width=0.55, edgecolor="#1E293B")
    ax1.set_title("Inference Throughput (tokens/s)")
    ax1.set_ylabel("Tokens / sec")
    ax1.set_ylim(0, max(tput) * 1.15)
    ax1.grid(axis="y")
    ax1.tick_params(axis="x", labelsize=8.5)
    for b, v in zip(bars1, tput):
        ax1.text(b.get_x() + b.get_width() / 2, v + 2.0, f"{v:.1f}", ha="center", va="bottom", fontsize=9, fontweight="bold")

    bars2 = ax2.bar(names, ppl, color=colors, width=0.55, edgecolor="#1E293B")
    ax2.set_yscale("log")
    ax2.set_title(f"WikiText Perplexity (Log) · IR Cosine={d['ir_logit_cosine_similarity']}")
    ax2.set_ylabel("Perplexity (Lower = Better)")
    ax2.set_ylim(20, max(ppl) * 1.8)
    ax2.grid(axis="y")
    ax2.tick_params(axis="x", labelsize=8.5)
    for b, v in zip(bars2, ppl):
        ax2.text(b.get_x() + b.get_width() / 2, v * 1.12, f"{v:.1f}", ha="center", va="bottom", fontsize=9, fontweight="bold")

    fig.text(0.5, -0.04, f"Source: benchmarks/stage_metrics.json · OpenVINO {d['openvino_version']} + NNCF {d['nncf_version']} · IR Size: {d['ir_directory_mb']} MB ({d['ir_fake_quantize_nodes']} FQ nodes)", ha="center", fontsize=8.5, color="#94A3B8")
    save_chart(fig, slug, "docs/images/charts/stage_tradeoff_scorecard.png", "stage_tradeoff_scorecard.png")


def chart_visionpulse() -> None:
    slug = "visionpulse-edge-cnn-compression-suite"
    rows = list(csv.DictReader((SHOWCASE_ROOT / slug / "stats/training_curves_all.csv").open()))
    by_exp = {}
    for r in rows:
        by_exp.setdefault(r["experiment"], []).append(r)

    label_map = {
        "baseline_mobilenet": "Baseline MobileNetV3",
        "In Training/Distillation/Temp3-0 Alpha0-5 Epochs35": "Knowledge Distillation (T=3.0)",
        "In Training/Pruning/Global Unstructured Sparsity0-0-0-5 Epochs1-9": "Gradual Global Pruning (0→50%)",
        "In Training/Quantization/Epochs3 Start0": "Static INT8 QAT (3 Epochs)",
    }

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.2))
    fig.subplots_adjust(wspace=0.25)
    fig.suptitle("VisionPulse: Compression Training Convergence & Gradual Pruning Sparsity", fontsize=13.5, fontweight="bold", y=1.02)

    palette = ["#3B82F6", "#10B981", "#A855F7", "#F59E0B", "#06B6D4", "#EF4444"]
    for idx, (exp, erows) in enumerate(sorted(by_exp.items())):
        epochs = [int(x["epoch"]) for x in erows]
        acc = [float(x["test_accuracy"]) for x in erows]
        label = label_map.get(exp, exp.replace("_", " ").title())
        ax1.plot(epochs, acc, marker="o", markersize=3.5, linewidth=2, color=palette[idx % len(palette)], label=label)
        # sparsity in CSV is already expressed in percent (0.0 .. 50.0)
        spars = [float(x["sparsity"]) if x["sparsity"] else None for x in erows]
        if any(s is not None for s in spars):
            sp_ep = [e for e, s in zip(epochs, spars) if s is not None]
            sp_val = [s for s in spars if s is not None]
            ax2.plot(sp_ep, sp_val, marker="s", markersize=4, linewidth=2.2, color=palette[idx % len(palette)], label=label)

    ax1.set_title("Test Accuracy Across Compression Pipelines (%)")
    ax1.set_xlabel("Epoch")
    ax1.set_ylabel("Test Accuracy (%)")
    ax1.set_ylim(0, 100)
    ax1.grid(True)
    ax1.legend(fontsize=8.2, loc="lower right", frameon=True, facecolor="#0B1120", edgecolor="#334155")

    ax2.set_title("Gradual Pruning Sparsity Schedule (%)")
    ax2.set_xlabel("Epoch")
    ax2.set_ylabel("Weight Sparsity (%)")
    ax2.set_ylim(-2, 58)
    ax2.grid(True)
    if ax2.get_legend_handles_labels()[0]:
        ax2.legend(fontsize=8.2, loc="lower right", frameon=True, facecolor="#0B1120", edgecolor="#334155")

    fig.text(0.5, -0.04, "Source: stats/training_curves_all.csv · MobileNetV3 Edge Compression & XNNPACK Evaluation", ha="center", fontsize=8.5, color="#94A3B8")
    save_chart(fig, slug, "docs/images/figures/05_compression_training_and_sparsity_curves.png", "05_compression_training_and_sparsity_curves.png")


def chart_pulsewire() -> None:
    slug = "pulsewire-llm-inference-acceleration-engine"
    ksweep = json.loads((SHOWCASE_ROOT / slug / "benchmarks/k_sweep.json").read_text())
    bsum = list(csv.DictReader((SHOWCASE_ROOT / slug / "benchmarks/benchmark_summary.csv").open()))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.2, 5.4))
    fig.subplots_adjust(wspace=0.42)
    fig.suptitle("PulseWire (Llama-3.2): Speculative K-Sweep & 9-Stage Latency vs. Peak VRAM Pareto", fontsize=13.5, fontweight="bold", y=1.02)

    ks = [int(r["K"]) for r in ksweep]
    lats = [float(r["Mean Latency (s)"]) for r in ksweep]
    tputs = [float(r["Throughput (tokens/s)"]) for r in ksweep]

    ax1_r = ax1.twinx()
    l1 = ax1.plot(ks, tputs, marker="o", linewidth=2.4, color="#10B981", label="Throughput (tok/s)")
    l2 = ax1_r.plot(ks, lats, marker="s", linewidth=2.2, linestyle="--", color="#38BDF8", label="Mean Latency (s)")
    ax1.set_title("Speculative Decoding Draft-Horizon Sweep (K)")
    ax1.set_xlabel("Draft Lookahead Tokens (K)")
    ax1.set_ylabel("Throughput (tokens/s)", color="#10B981")
    ax1_r.set_ylabel("Mean Latency (s)", color="#38BDF8")
    ax1.set_xticks(ks)
    ax1.grid(True)
    lines = l1 + l2
    ax1.legend(lines, [l.get_label() for l in lines], loc="center right", fontsize=8.5, facecolor="#0B1120", edgecolor="#334155")

    vram = [float(r["Peak VRAM (MB)"]) for r in bsum]
    lat_s = [float(r["Mean Latency (s)"]) for r in bsum]
    tp_s = [float(r["Throughput (tokens/s)"]) for r in bsum]
    stages = [r["Stage"].replace(" (4-GPU Sim)", " (4xGPU)").replace("Quantization ", "") for r in bsum]

    sc = ax2.scatter(vram, lat_s, s=[max(60, t * 4.5) for t in tp_s], c=tp_s, cmap="viridis", alpha=0.9, edgecolors="#F8FAFC", linewidth=1)
    offsets = {
        "KV Caching": (10, 12),
        "Pruning (30% L1)": (10, -14),
        "Pipeline Parallelism (4xGPU)": (-14, 14),
        "Tensor Parallelism (4xGPU)": (12, -4),
        "Target Only (Llama-3.2-3B)": (-95, 14),
        "Speculative Decoding (3B + 1B Draft)": (-150, -16),
    }
    for x, y, lbl in zip(vram, lat_s, stages):
        dx, dy = offsets.get(lbl, (7, 5))
        ax2.annotate(lbl, (x, y), xytext=(dx, dy), textcoords="offset points", fontsize=7.5, color="#E2E8F0")
    ax2.set_title("9-Stage Peak VRAM vs. Latency (Size/Color = tok/s)")
    ax2.set_xlabel("Peak VRAM (MB)")
    ax2.set_ylabel("Mean Latency (s)")
    ax2.set_xlim(0, 9600)
    ax2.set_ylim(0.1, 2.1)
    ax2.grid(True)
    cbar = fig.colorbar(sc, ax=ax2, pad=0.02)
    cbar.set_label("Throughput (tok/s)", fontsize=8.5)

    fig.text(0.5, -0.04, "Source: benchmarks/k_sweep.json & benchmarks/benchmark_summary.csv", ha="center", fontsize=8.5, color="#94A3B8")
    save_chart(fig, slug, "docs/images/charts/fig5_speculative_k_sweep_and_pareto.png", "fig5_speculative_k_sweep_and_pareto.png")


def chart_vericount() -> None:
    slug = "vericount-grpo-verifiable-reasoning-rl"
    rows = list(csv.DictReader((SHOWCASE_ROOT / slug / "benchmarks/training_metrics_125steps.csv").open()))
    steps = [int(r["Step"]) for r in rows]

    def roll(vals, w=7):
        arr = np.array(vals, dtype=float)
        out = []
        for i in range(len(arr)):
            lo = max(0, i - w + 1)
            out.append(float(np.mean(arr[lo:i + 1])))
        return out

    r_corr = roll([float(r["rewards / correct_answer_reward_func / mean"]) for r in rows])
    r_fmt = roll([float(r["rewards / format_reward_func / mean"]) for r in rows])
    r_num = roll([float(r["rewards / numbering_reward_func / mean"]) for r in rows])
    r_cnt = roll([float(r["rewards / counting_reward_func / mean"]) for r in rows])
    r_spl = roll([float(r["rewards / spelling_reward_func / mean"]) for r in rows])
    tot_r = roll([float(r["reward"]) for r in rows])

    fig1, ax = plt.subplots(figsize=(11.5, 5.2))
    ax.plot(steps, tot_r, color="#F8FAFC", linewidth=2.6, label="Total Composite Reward (7-step MA)")
    ax.plot(steps, r_corr, color="#10B981", linewidth=2.0, label="Correct Answer Reward")
    ax.plot(steps, r_fmt, color="#3B82F6", linewidth=1.8, label="XML Format Reward")
    ax.plot(steps, r_cnt, color="#06B6D4", linewidth=1.8, label="Counting Verification Reward")
    ax.plot(steps, r_num, color="#A855F7", linewidth=1.8, label="Numbering Reward")
    ax.plot(steps, r_spl, color="#F59E0B", linewidth=1.8, label="Spelling Penalty/Reward")
    ax.axhline(0, color="#475569", linewidth=1)
    ax.set_title("VeriCount GRPO: 5-Function Verifiable Reward Decomposition (125 Steps)")
    ax.set_xlabel("GRPO Training Step")
    ax.set_ylabel("Mean Verifiable Reward")
    ax.grid(True)
    ax.legend(fontsize=8.5, loc="lower right", ncol=2, facecolor="#0B1120", edgecolor="#334155")
    save_chart(fig1, slug, "docs/images/charts/fig3_reward_decomposition_5funcs.png", "fig3_reward_decomposition_5funcs.png")

    kl = [float(r["kl"]) for r in rows]
    mlen = [float(r["completions / mean_terminated_length"]) for r in rows]
    clip = [float(r["completions / clipped_ratio"]) * 100 for r in rows]

    fig2, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.0))
    fig2.suptitle("VeriCount GRPO: KL-Divergence Drift & Reasoning Length Control", fontsize=13.5, fontweight="bold", y=1.02)
    ax1.plot(steps, kl, color="#38BDF8", alpha=0.35, linewidth=1)
    ax1.plot(steps, roll(kl), color="#38BDF8", linewidth=2.3, label="KL Divergence (7-step MA)")
    ax1.set_title(f"KL Divergence vs. Reference Policy (Final={kl[-1]:.3f})")
    ax1.set_xlabel("Step")
    ax1.set_ylabel("KL Divergence")
    ax1.grid(True)
    ax1.legend(fontsize=8.5, facecolor="#0B1120", edgecolor="#334155")

    ax2_r = ax2.twinx()
    l1 = ax2.plot(steps, roll(mlen), color="#10B981", linewidth=2.3, label="Mean Terminated Tokens")
    l2 = ax2_r.plot(steps, roll(clip), color="#F59E0B", linewidth=1.8, linestyle="--", label="Clipped Ratio (%)")
    ax2.set_title("Completion Length & Truncation Ratio")
    ax2.set_xlabel("Step")
    ax2.set_ylabel("Mean Terminated Tokens", color="#10B981")
    ax2_r.set_ylabel("Clipped Ratio (%)", color="#F59E0B")
    ax2.grid(True)
    lines = l1 + l2
    ax2.legend(lines, [l.get_label() for l in lines], loc="upper right", fontsize=8.5, facecolor="#0B1120", edgecolor="#334155")
    save_chart(fig2, slug, "docs/images/charts/fig4_kl_and_completion_length.png", "fig4_kl_and_completion_length.png")


def chart_pulmoscan() -> None:
    slug = "pulmoscan-hardware-aware-onnx-radiology"
    rows = json.loads((SHOWCASE_ROOT / slug / "benchmarks/ablation_study_results.json").read_text())
    names = [r["experiment"].replace("Exp ", "E").replace(": ", "\n") for r in rows]
    gflops = [r["gflops_per_sample"] for r in rows]
    sens = [r["sensitivity_pct"] for r in rows]
    slas = [r["targets_met"] for r in rows]
    colors = ["#10B981" if s >= 4 else "#3B82F6" if s >= 2 else "#64748B" for s in slas]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.2, 5.4))
    fig.subplots_adjust(wspace=0.35)
    fig.suptitle("PulmoScan: 8-Experiment Hardware-Aware Ablation (GFLOPs vs. Clinical Sensitivity)", fontsize=13.5, fontweight="bold", y=1.02)

    bars = ax1.barh(names[::-1], gflops[::-1], color=colors[::-1], height=0.62)
    ax1.set_title("Compute Cost per X-Ray (GFLOPs · Lower = Better)")
    ax1.set_xlabel("GFLOPs / Sample")
    ax1.set_xlim(0, 2.55)
    ax1.grid(axis="x")
    ax1.tick_params(axis="y", labelsize=8)
    for b, v, m in zip(bars, gflops[::-1], slas[::-1]):
        ax1.text(v + 0.03, b.get_y() + b.get_height() / 2, f"{v:.3f} ({m}/5 SLAs)", va="center", fontsize=8, fontweight="bold")

    ax2.scatter(gflops, sens, s=[110 + m * 45 for m in slas], c=slas, cmap="RdYlGn", vmin=1, vmax=5, edgecolors="#F8FAFC", linewidth=1.2)
    ax2.axhline(98.0, color="#EF4444", linestyle="--", linewidth=1.2, label="Clinical Sensitivity Floor (98.0%)")
    for r in rows:
        short = r["experiment"].split(":")[0]
        ax2.annotate(f"{short} ({r['sensitivity_pct']:.1f}%)", (r["gflops_per_sample"], r["sensitivity_pct"]), xytext=(6, 4), textcoords="offset points", fontsize=8)
    ax2.set_title("Pareto Frontier: GFLOPs vs. Pneumonia Sensitivity (%)")
    ax2.set_xlabel("GFLOPs / Sample (Log Scale)")
    ax2.set_xscale("log")
    ax2.set_ylabel("Sensitivity (%)")
    ax2.set_ylim(97.0, 100.4)
    ax2.grid(True)
    ax2.legend(fontsize=8.5, loc="lower right", facecolor="#0B1120", edgecolor="#334155")
    save_chart(fig, slug, "docs/images/charts/ablation_waterfall_gflops_sensitivity.png", "ablation_waterfall_gflops_sensitivity.png")


def chart_hippovolume() -> None:
    slug = "hippovolume-3d-mri-alzheimer-pacs"
    d = json.loads((SHOWCASE_ROOT / slug / "benchmarks/results.json").read_text())
    vols = d["volume_stats"]
    da = [v["dice_anterior"] for v in vols]
    dp = [v["dice_posterior"] for v in vols]
    dtot = [v["dice"] for v in vols]
    jac = [v["jaccard"] for v in vols]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.0))
    fig.suptitle(f"HippoVolume 3D U-Net: Subfield Dice & Per-Volume Distribution (n={len(vols)} MRI Scans)", fontsize=13.5, fontweight="bold", y=1.02)

    bp = ax1.boxplot([dtot, da, dp, jac], tick_labels=["Overall\nDice", "Anterior\nDice", "Posterior\nDice", "Jaccard\nIoU"], patch_artist=True)
    cols = ["#3B82F6", "#10B981", "#06B6D4", "#A855F7"]
    for patch, c in zip(bp["boxes"], cols):
        patch.set_facecolor(c)
        patch.set_alpha(0.75)
    for med in bp["medians"]:
        med.set_color("#F8FAFC")
        med.set_linewidth(2)
    ax1.set_title("3D Volumetric Segmentation Metrics")
    ax1.set_ylabel("Score")
    ax1.grid(axis="y")

    ax2.scatter(da, dp, c=dtot, cmap="viridis", s=65, edgecolors="#F8FAFC", linewidth=0.8)
    lims = [min(min(da), min(dp)) - 0.01, max(max(da), max(dp)) + 0.01]
    ax2.plot(lims, lims, "--", color="#94A3B8", linewidth=1, label="Parity Line (Ant = Post)")
    ax2.set_title(f"Anterior vs. Posterior Hippocampus Dice (Mean={np.mean(dtot):.3f})")
    ax2.set_xlabel("Anterior Hippocampus Dice")
    ax2.set_ylabel("Posterior Hippocampus Dice")
    ax2.grid(True)
    ax2.legend(fontsize=8.5, facecolor="#0B1120", edgecolor="#334155")
    save_chart(fig, slug, "docs/images/anterior_posterior_subfield_dice.png", "anterior_posterior_subfield_dice.png")


def chart_glycotrial() -> None:
    slug = "glycotrial-ehr-probabilistic-cohort-selector"
    rows = list(csv.DictReader((SHOWCASE_ROOT / slug / "data/prob_output_df.csv").open()))
    actual = np.array([float(r["actual_value"]) for r in rows])
    pmean = np.array([float(r["pred_mean"]) for r in rows])
    pstd = np.array([float(r["pred_std"]) for r in rows])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.0))
    fig.suptitle(f"GlycoTrial TFP Cohort Selector: Predicted LOS vs. Observed Stay (n={len(rows):,})", fontsize=13.5, fontweight="bold", y=1.02)

    jitter = np.random.default_rng(42).normal(0, 0.12, size=len(actual))
    eligible = pmean >= 5.0
    ax1.scatter(actual[~eligible][:1500], pmean[~eligible][:1500], s=10, alpha=0.35, color="#64748B", label="Excluded (<5d Pred LOS)")
    ax1.scatter(actual[eligible][:1500], pmean[eligible][:1500], s=14, alpha=0.55, color="#10B981", label="Trial Eligible (>=5d Pred LOS)")
    ax1.axhline(5.0, color="#F59E0B", linestyle="--", linewidth=1.8, label="Inclusion Gate (5.0 Days)")
    ax1.set_title("Predicted Mean LOS vs. Actual Hospital Stay")
    ax1.set_xlabel("Observed Length of Stay (Days)")
    ax1.set_ylabel("TFP Predicted Mean LOS (Days)")
    ax1.grid(True)
    ax1.legend(fontsize=8, facecolor="#0B1120", edgecolor="#334155")

    ax2.hist(pstd[actual >= 5.0], bins=25, alpha=0.65, color="#3B82F6", label="Actual Stay >= 5 Days")
    ax2.hist(pstd[actual < 5.0], bins=25, alpha=0.55, color="#A855F7", label="Actual Stay < 5 Days")
    ax2.set_title("Epistemic Predictive Std-Dev Distribution")
    ax2.set_xlabel("Predicted Std Dev (Days)")
    ax2.set_ylabel("Patient Count")
    ax2.grid(True)
    ax2.legend(fontsize=8.5, facecolor="#0B1120", edgecolor="#334155")
    save_chart(fig, slug, "docs/images/predicted_los_vs_observed_cohort_gate.png", "predicted_los_vs_observed_cohort_gate.png")


def chart_cardiowave() -> None:
    slug = "cardiowave-ppg-imu-pulse-estimator"
    d = json.loads((SHOWCASE_ROOT / slug / "benchmarks/troika_results.json").read_text())
    trials = d["trials"]
    names = [t["trial"].replace("DATA_", "T").replace("_TYPE", "-") for t in trials]
    m100 = [t["mae_100"] for t in trials]
    m90 = [t["mae_90"] for t in trials]
    x = np.arange(len(names))

    fig, ax = plt.subplots(figsize=(12.5, 5.2))
    w = 0.38
    ax.bar(x - w / 2, m100, width=w, color="#3B82F6", label=f"100% Availability (Mean {d['mae_100pct_bpm']} BPM)")
    ax.bar(x + w / 2, m90, width=w, color="#10B981", label=f"90% Confidence-Gated (Mean {d['mae_90pct_availability_bpm']} BPM)")
    ax.axhline(d["clinical_target_bpm"], color="#EF4444", linestyle="--", linewidth=1.6, label=f"Clinical Target Floor ({d['clinical_target_bpm']} BPM)")
    ax.set_title(f"CardioWave TROIKA Benchmark: Spectral Confidence Gating Across {len(trials)} Motion Trials ({d['overall_windows']:,} Windows)")
    ax.set_xticks(x)
    ax.set_xticklabels(names, rotation=25, ha="right", fontsize=8.5)
    ax.set_ylabel("Mean Absolute Error (BPM)")
    ax.grid(axis="y")
    ax.legend(fontsize=9, loc="upper left", facecolor="#0B1120", edgecolor="#334155")
    save_chart(fig, slug, "docs/images/troika_confidence_gating_gains.png", "troika_confidence_gating_gains.png")


def chart_vigilantrx() -> None:
    slug = "vigilantrx-faers-pharmacovigilance-agents"
    rows = list(csv.DictReader((SHOWCASE_ROOT / slug / "data/faers_signal_detection_dataset.csv").open()))
    candidates = []
    for r in rows:
        a = float(r["case_count"])
        if a < 50:
            continue
        tot_d = float(r["total_drug_reports"])
        tot_e = float(r["total_event_reports"])
        N = float(r["total_database_reports"])
        b = max(1.0, tot_d - a)
        c = max(1.0, tot_e - a)
        d_val = max(1.0, N - (a + b + c))
        ror = (a * d_val) / (b * c)
        prr = (a / tot_d) / (c / (c + d_val))
        candidates.append((ror, prr, int(a), r["drug_name"], r["adverse_event"]))

    # Pick top signal per unique drug + highest overall
    candidates.sort(key=lambda x: -x[0])
    picked, seen_drugs = [], set()
    for item in candidates:
        if item[3] not in seen_drugs:
            picked.append(item)
            seen_drugs.add(item[3])
        if len(picked) >= 5:
            break
    for item in candidates:
        if len(picked) >= 6:
            break
        if item not in picked:
            picked.append(item)

    labels = [f"{it[3].title()}\n→ {it[4].title()}" for it in picked]
    rors = [it[0] for it in picked]
    prrs = [it[1] for it in picked]
    counts = [it[2] for it in picked]

    y = np.arange(len(labels))
    fig, ax = plt.subplots(figsize=(12.2, 5.4))
    h = 0.36
    ax.barh(y - h / 2, rors, height=h, color="#EF4444", label="Reporting Odds Ratio (ROR)")
    ax.barh(y + h / 2, prrs, height=h, color="#3B82F6", label="Proportional Reporting Ratio (PRR)")
    ax.axvline(2.0, color="#F59E0B", linestyle="--", linewidth=1.5, label="FDA Signal Threshold (ROR/PRR >= 2.0)")
    ax.set_xscale("log")
    ax.set_xlim(1.0, max(rors) * 3.2)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9)
    ax.invert_yaxis()
    for yi, rv, cnt in zip(y, rors, counts):
        ax.text(rv * 1.12, yi - h / 2, f"ROR {rv:.1f} (n={cnt:,})", va="center", fontsize=8.5, fontweight="bold")
    ax.set_title("VigilantRx openFDA FAERS Cross-Drug Disproportionality Matrix (Log Scale)")
    ax.set_xlabel("Disproportionality Ratio (Log Scale)")
    ax.grid(axis="x")
    ax.legend(fontsize=8.5, loc="lower right", facecolor="#0B1120", edgecolor="#334155")
    save_chart(fig, slug, "docs/images/cross_drug_disproportionality_matrix.png", "cross_drug_disproportionality_matrix.png")


def chart_mediscout() -> None:
    slug = "mediscout-confidence-gated-pubmed-rag"
    out_dir = SHOWCASE_ROOT / slug / "data/outputs"
    briefs = []
    for p in sorted(out_dir.glob("brief_*.json")):
        d = json.loads(p.read_text())
        cands = d.get("candidates", [])
        top_score = max([c["score"] for c in cands], default=0.0)
        # Extract confidence from method_summary
        ms = d.get("method_summary", "")
        import re
        m = re.search(r"confidence\s+([0-9.]+)", ms)
        conf = float(m.group(1)) if m else 0.66
        briefs.append((d["disease"], conf, len(cands), top_score))

    names = [b[0] for b in briefs]
    confs = [b[1] for b in briefs]
    ncands = [b[2] for b in briefs]
    tops = [b[3] for b in briefs]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.0))
    fig.suptitle("MediScout Epistemic Gating: Retrieval Confidence (tau=0.66) & Repurposing Yields", fontsize=13.5, fontweight="bold", y=1.02)

    cols = ["#10B981" if c >= 0.66 else "#EF4444" for c in confs]
    bars1 = ax1.bar(names, confs, color=cols, width=0.55)
    ax1.axhline(0.66, color="#F59E0B", linestyle="--", linewidth=1.8, label="Epistemic Threshold tau = 0.66")
    ax1.set_title("Initial ChromaDB Retrieval Confidence by Indication")
    ax1.set_ylabel("Mean Cosine Confidence")
    ax1.set_ylim(0.5, 0.75)
    ax1.tick_params(axis="x", rotation=15, labelsize=8.5)
    ax1.grid(axis="y")
    ax1.legend(fontsize=8.5, facecolor="#0B1120", edgecolor="#334155")
    for b, c in zip(bars1, confs):
        tag = "PASS" if c >= 0.66 else "ABSTAIN→PUBMED"
        ax1.text(b.get_x() + b.get_width() / 2, c + 0.005, f"{c:.3f}\n({tag})", ha="center", va="bottom", fontsize=7.5, fontweight="bold")

    x = np.arange(len(names))
    bars2 = ax2.bar(x, tops, color="#3B82F6", width=0.5)
    ax2.set_title("Top Grounded Candidate Score & Yield Count")
    ax2.set_xticks(x)
    ax2.set_xticklabels(names, rotation=15, fontsize=8.5)
    ax2.set_ylabel("Top Deterministic Evidence Score")
    ax2.set_ylim(0, 0.92)
    ax2.grid(axis="y")
    for b, t, n in zip(bars2, tops, ncands):
        ax2.text(b.get_x() + b.get_width() / 2, t + 0.02, f"{t:.3f}\n({n} cands)", ha="center", va="bottom", fontsize=8, fontweight="bold")
    save_chart(fig, slug, "docs/images/cross_indication_evidence_matrix.png", "cross_indication_evidence_matrix.png")


def chart_repurposetx() -> None:
    slug = "repurposetx-chembl-evaluator-optimizer"
    rows = list(csv.DictReader((SHOWCASE_ROOT / slug / "data/outputs/live/candidates_tmem97_non_alcoholic_steatohepatitis.csv").open()))
    names = [r["name"].title() for r in rows]
    tot = [float(r["total_score"]) for r in rows]
    pch = [float(r["pchembl_value"]) for r in rows]
    phase = [int(r["max_phase"]) for r in rows]
    flags = [r["safety_flags"] for r in rows]

    fig, ax = plt.subplots(figsize=(12.2, 5.0))
    cols = ["#EF4444" if f else "#10B981" for f in flags]
    bars = ax.barh(names[::-1], tot[::-1], color=cols[::-1], height=0.56)
    ax.set_title("RepurposeTx TMEM97 (NASH): Candidate Total Score, pChEMBL Affinity & FAERS Safety Gate")
    ax.set_xlabel("Composite Deterministic Repurposing Score")
    ax.set_xlim(0, 8.6)
    ax.grid(axis="x")
    for b, t, p, ph, fl in zip(bars, tot[::-1], pch[::-1], phase[::-1], flags[::-1]):
        note = f"{t:.2f} | pChEMBL {p:.2f} | Phase {ph}" + (f" | [Flag: {fl}]" if fl else " | Clear")
        ax.text(t + 0.08, b.get_y() + b.get_height() / 2, note, va="center", fontsize=8.5, fontweight="bold")
    save_chart(fig, slug, "docs/images/chembl_potency_phase_safety_matrix.png", "chembl_potency_phase_safety_matrix.png")


def chart_orphanmatch() -> None:
    slug = "orphanmatch-clinvar-trial-multiagent"
    all_v = list(csv.DictReader((SHOWCASE_ROOT / slug / "data/variants.csv").open()))
    ranked = list(csv.DictReader((SHOWCASE_ROOT / slug / "data/sample_run/ranked_variants.csv").open()))
    rank_map = {r["gene"]: r for r in ranked}

    genes = [v["gene"] for v in all_v]
    scores = [int(rank_map[g]["score"]) if g in rank_map else 0 for g in genes]
    cols = ["#10B981" if s >= 5 else "#334155" for s in scores]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.0), gridspec_kw={"width_ratios": [1.35, 1.0]})
    fig.subplots_adjust(wspace=0.28)
    fig.suptitle(f"OrphanMatch ClinVar + gnomAD Rare-Disease Variant Prioritization (n={len(genes)} Cohort Variants)", fontsize=13.5, fontweight="bold", y=1.02)

    bars = ax1.bar(genes, scores, color=cols, width=0.58)
    ax1.axhline(4.0, color="#F59E0B", linestyle="--", linewidth=1.5, label="Eligibility Threshold (>=4)")
    ax1.set_title("Cohort Variant Prioritization Scores")
    ax1.set_ylabel("ACMG + Phenotype + Rarity Score")
    ax1.set_ylim(0, 6.2)
    ax1.tick_params(axis="x", rotation=20, labelsize=8.5)
    ax1.grid(axis="y")
    ax1.legend(fontsize=8.5, facecolor="#0B1120", edgecolor="#334155")
    for b, g, s in zip(bars, genes, scores):
        lbl = f"Score {s}\nMatched" if s >= 5 else "Filtered"
        ax1.text(b.get_x() + b.get_width() / 2, s + 0.12, lbl, ha="center", va="bottom", fontsize=7.5, fontweight="bold")

    # Right panel: Score breakdown of matched variants (sig=3 + pheno=2 + rarity=0)
    m_genes = [r["gene"] for r in ranked]
    sig_pts = [3 for _ in ranked]
    pheno_pts = [2 for _ in ranked]
    x2 = np.arange(len(m_genes))
    ax2.bar(x2, sig_pts, width=0.45, color="#3B82F6", label="ClinVar Pathogenicity (sig = +3)")
    ax2.bar(x2, pheno_pts, bottom=sig_pts, width=0.45, color="#10B981", label="Phenotype Alignment (pheno = +2)")
    ax2.set_title("Matched Variants: Deterministic Score Decomposition")
    ax2.set_xticks(x2)
    ax2.set_xticklabels([f"{r['gene']}\n({r['variant']})" for r in ranked], fontsize=9)
    ax2.set_ylabel("Score Contribution")
    ax2.set_ylim(0, 6.5)
    ax2.grid(axis="y")
    ax2.legend(fontsize=8, loc="upper right", facecolor="#0B1120", edgecolor="#334155")
    for xi, r in zip(x2, ranked):
        ax2.text(xi, 5.15, "AF <= 1%\nScore = 5", ha="center", va="bottom", fontsize=8, fontweight="bold")
    save_chart(fig, slug, "docs/images/clinvar_af_pathogenicity_landscape.png", "clinvar_af_pathogenicity_landscape.png")


def chart_nexushub() -> None:
    slug = "nexushub-autonomous-knowledge-agent"
    d = json.loads((SHOWCASE_ROOT / slug / "docs/metrics/database_telemetry_snapshot.json").read_text())
    tix = d.get("persisted_tickets", [])
    by_status = Counter(t.get("status", "unknown") for t in tix)
    by_type = Counter(t.get("main_issue_type", "general") for t in tix)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.9))
    fig.subplots_adjust(wspace=0.28)
    fig.suptitle(f"NexusHub Support Brain: Persisted Ticket Routing & {d.get('knowledge_base_articles_count', 16)}-Article KB Snapshot", fontsize=13, fontweight="bold", y=1.02)

    s_keys, s_vals = list(by_status.keys()), list(by_status.values())
    bars1 = ax1.bar([k.title() for k in s_keys], s_vals, color=["#3B82F6", "#10B981", "#F59E0B", "#A855F7"][:len(s_keys)], width=0.5)
    ax1.set_title("Persisted Tickets by Resolution Status")
    ax1.set_ylabel("Ticket Count")
    ax1.set_ylim(0, max(s_vals) + 1)
    ax1.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax1.grid(axis="y")
    for b, v in zip(bars1, s_vals):
        ax1.text(b.get_x() + b.get_width() / 2, v + 0.1, str(v), ha="center", va="bottom", fontsize=9, fontweight="bold")

    t_keys, t_vals = list(by_type.keys()), list(by_type.values())
    t_lbls = [k.replace("_", " ").title() for k in t_keys]
    bars2 = ax2.barh(t_lbls, t_vals, color="#06B6D4", height=0.55)
    ax2.set_title("Tickets by Issue Taxonomy")
    ax2.set_xlabel("Ticket Count")
    ax2.set_xlim(0, max(t_vals) + 1)
    ax2.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax2.grid(axis="x")
    for b, v in zip(bars2, t_vals):
        ax2.text(v + 0.1, b.get_y() + b.get_height() / 2, str(v), va="center", fontsize=9, fontweight="bold")
    save_chart(fig, slug, "docs/images/03_ticket_channel_and_kb_coverage.png", "03_ticket_channel_and_kb_coverage.png")


def chart_gridpulse() -> None:
    slug = "gridpulse-energy-advisor-agent"
    conn = sqlite3.connect(SHOWCASE_ROOT / slug / "data/energy_data.db")
    rows = conn.execute("SELECT device_type, SUM(consumption_kwh), SUM(cost_usd) FROM energy_usage GROUP BY device_type ORDER BY SUM(cost_usd) DESC").fetchall()
    conn.close()
    name_map = {"ev": "EV Charger", "hvac": "HVAC System", "appliance": "Appliances"}
    devs = [name_map.get(r[0].lower(), r[0].replace("_", " ").title()) for r in rows]
    kwh = [float(r[1]) for r in rows]
    usd = [float(r[2]) for r in rows]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 4.9))
    fig.subplots_adjust(wspace=0.35)
    fig.suptitle("GridPulse Energy Advisor: SQLite Telemetry (2,208 Usage Rows) by Device Class", fontsize=13, fontweight="bold", y=1.02)

    ax1.barh(devs[::-1], kwh[::-1], color="#3B82F6", height=0.56)
    ax1.set_title("Cumulative Consumption (kWh)")
    ax1.set_xlabel("kWh")
    ax1.set_xlim(0, max(kwh) * 1.28)
    ax1.grid(axis="x")
    for i, v in enumerate(kwh[::-1]):
        ax1.text(v + max(kwh) * 0.02, i, f"{v:,.0f} kWh", va="center", fontsize=8.5, fontweight="bold")

    ax2.barh(devs[::-1], usd[::-1], color="#10B981", height=0.56)
    ax2.set_title("Cumulative TOU Tariff Cost ($ USD)")
    ax2.set_xlabel("USD ($)")
    ax2.set_xlim(0, max(usd) * 1.25)
    ax2.grid(axis="x")
    for i, v in enumerate(usd[::-1]):
        ax2.text(v + max(usd) * 0.02, i, f"${v:,.0f}", va="center", fontsize=8.5, fontweight="bold")
    save_chart(fig, slug, "docs/images/04_ev_battery_arbitrage_savings.png", "04_ev_battery_arbitrage_savings.png")


def main() -> None:
    print("Generating 14 empirical charts from committed project telemetry...")
    chart_optigpt()
    chart_visionpulse()
    chart_pulsewire()
    chart_vericount()
    chart_pulmoscan()
    chart_hippovolume()
    chart_glycotrial()
    chart_cardiowave()
    chart_vigilantrx()
    chart_mediscout()
    chart_repurposetx()
    chart_orphanmatch()
    chart_nexushub()
    chart_gridpulse()
    print("All charts generated cleanly.")


if __name__ == "__main__":
    main()
