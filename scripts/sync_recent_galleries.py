#!/usr/bin/env python3
"""
Localizes all existing + newly generated charts/screenshots for the 17 recent
projects (Nov 28 – Dec 23) into assets/telemetry/charts/<slug>/ and updates
data/portfolio.json with publication-grade {caption, url} gallery entries.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

SHOWCASE_ROOT = Path(__file__).resolve().parents[2]
SITE_ROOT = Path(__file__).resolve().parents[1]
PORTFOLIO_JSON = SITE_ROOT / "data" / "portfolio.json"
CHARTS_ROOT = SITE_ROOT / "assets" / "telemetry" / "charts"

# (repo_rel_path, site_filename, caption)
RECENT_GALLERIES: dict[str, tuple[str, list[tuple[str, str, str]]]] = {
    "optigpt-pruned-openvino-int8-engine": (
        "OptiGPT — Pruned & OpenVINO INT8 Causal LM Architecture Blueprint",
        [
            ("docs/images/charts/stage_tradeoff_scorecard.png", "stage_tradeoff_scorecard.png", "5-Stage Pruning, Fine-Tuning & OpenVINO INT8 Throughput vs. Perplexity Scorecard"),
            ("docs/images/charts/latency_comparison.png", "latency_comparison.png", "Per-Token Latency Comparison: FP16 GPU vs. Pruned vs. INC INT8 vs. OpenVINO NNCF IR"),
            ("docs/images/charts/perplexity_comparison.png", "perplexity_comparison.png", "WikiText Perplexity Recovery Across Attention-Head Pruning & Fine-Tuning"),
            ("docs/images/charts/memory_usage_cpu_ram.png", "memory_usage_cpu_ram.png", "CPU RAM Footprint: PyTorch INC vs. OpenVINO INT8 IR (118.56 MB)"),
            ("docs/images/charts/memory_usage_gpu_vram.png", "memory_usage_gpu_vram.png", "GPU VRAM Footprint Before & After 20% Structured Head Pruning"),
        ],
    ),
    "visionpulse-edge-cnn-compression-suite": (
        "VisionPulse — Edge CNN Compression & Mobile XNNPACK Architecture Blueprint",
        [
            ("docs/images/figures/01_pareto_frontier_size_latency_accuracy.png", "01_pareto_frontier_size_latency_accuracy.png", "Pareto Frontier: Model Size, Mobile Latency (ms) & Test Accuracy Across Pipelines"),
            ("docs/images/figures/02_champion_pipeline_progression.png", "02_champion_pipeline_progression.png", "Champion Compression Pipeline Progression (Pruning -> INT8 Quantization -> XNNPACK)"),
            ("docs/images/figures/03_layer_outlier_diagnostic.png", "03_layer_outlier_diagnostic.png", "Per-Layer Activation Outlier & Quantization Sensitivity Diagnostic"),
            ("docs/images/figures/04_per_class_accuracy_heatmap.png", "04_per_class_accuracy_heatmap.png", "Per-Class Accuracy Retention Heatmap Across Compressed MobileNetV3 Variants"),
            ("docs/images/figures/05_compression_training_and_sparsity_curves.png", "05_compression_training_and_sparsity_curves.png", "Epoch-by-Epoch Compression Training Convergence & Gradual Pruning Sparsity"),
        ],
    ),
    "pulsewire-llm-inference-acceleration-engine": (
        "PulseWire — Llama-3.2 Inference Acceleration Enterprise Blueprint",
        [
            ("docs/images/charts/fig1_latency_comparison.png", "fig1_latency.png", "Mean, Median & P99 Latency Across 9 Inference Acceleration Stages"),
            ("docs/images/charts/fig2_throughput_comparison.png", "fig2_throughput.png", "Token Generation Throughput Scaling (DeepSpeed 4-GPU TP = 94.11 tok/s)"),
            ("docs/images/charts/fig3_memory_footprint.png", "fig3_vram.png", "Model Memory & Peak VRAM Footprint (NF4 -56.4% Peak VRAM)"),
            ("docs/images/charts/fig4_rouge_quality.png", "fig4_rouge.png", "ROUGE-1 / ROUGE-2 / ROUGE-L Quality Retention (Lossless 3B+1B Speculative)"),
            ("docs/images/charts/fig5_speculative_k_sweep_and_pareto.png", "fig5_speculative_k_sweep_and_pareto.png", "Speculative Draft-Horizon Sweep (K=3,5,8) & 9-Stage Peak VRAM vs. Latency Pareto"),
        ],
    ),
    "vericount-grpo-verifiable-reasoning-rl": (
        "VeriCount — GRPO Verifiable-Reward Reasoning RL Architecture Blueprint",
        [
            ("docs/images/charts/plot_full.png", "plot_full.png", "GRPO Full 125-Step Reward & Accuracy Progression (68.6% -> 92.3%)"),
            ("docs/images/charts/fig3_reward_decomposition_5funcs.png", "fig3_reward_decomposition_5funcs.png", "5-Function Deterministic Reward Decomposition (Correctness, Format, Numbering, Counting, Spelling)"),
            ("docs/images/charts/fig4_kl_and_completion_length.png", "fig4_kl_and_completion_length.png", "KL-Divergence Drift (0.203) vs. Mean Terminated Reasoning Length & Clipping Ratio"),
            ("docs/images/charts/plot_quick.png", "plot_quick.png", "GRPO Quick Validation Run Smoke Benchmark"),
        ],
    ),
    "pulmoscan-hardware-aware-onnx-radiology": (
        "PulmoScan — Hardware-Aware Medical Vision & FP16 ONNX Blueprint",
        [
            ("docs/images/charts/nb03_fig01_cell19.png", "slas_vs_targets.png", "Architecture Optimization Results vs. 5 Production Clinical SLAs"),
            ("docs/images/charts/nb02_fig05_cell39.png", "onnx_fp16_scaling.png", "ONNX Runtime FP16 CUDA Execution Provider Latency & Throughput Scaling"),
            ("docs/images/charts/nb02_fig02_cell35.png", "batch_size_analysis.png", "Batch Size Latency, Throughput & Scaling Efficiency Curves (BS=1..128)"),
            ("docs/images/charts/ablation_waterfall_gflops_sensitivity.png", "ablation_waterfall_gflops_sensitivity.png", "8-Experiment Hardware-Aware Ablation: GFLOPs (-98.46%) vs. Clinical Sensitivity (98.97%)"),
            ("docs/images/charts/nb01_fig02_cell11.png", "nb01_fig02_cell11.png", "Baseline ResNet-18 Layer Bottleneck & Memory Footprint Diagnostic"),
        ],
    ),
    "thoraxiq-dicom-pneumonia-fda-triage": (
        "ThoraxIQ — FDA 510(k) DICOM Chest X-Ray Triage Architecture Blueprint",
        [
            ("docs/images/roc_pr_f1_curves.png", "roc_pr_f1_curves.png", "ROC, Precision-Recall & F1 Threshold Calibration Curves (F1 = 0.72)"),
            ("docs/images/gradcam_examples.png", "gradcam_examples.png", "Grad-CAM Spatial Saliency Overlays for Radiologist Verification"),
            ("docs/images/train_val_loss_comparison.png", "train_val_loss_comparison.png", "VGG16 Transfer-Learning Train vs. Validation Loss Convergence"),
            ("docs/images/inference_valid_dicoms.png", "inference_valid_dicoms.png", "DICOM Gate Inference Validation Grid (AP/PA View & Modality Checks)"),
            ("docs/images/val_predictions_grid.png", "val_predictions_grid.png", "Validation Cohort Probability Calibration & Triage Prediction Grid"),
            ("docs/images/eda_disease_comorbidities.png", "eda_disease_comorbidities.png", "NIH ChestX-ray14 (112k Studies) Thoracic Comorbidity Co-Occurrence Matrix"),
            ("docs/images/eda_demographics_views.png", "eda_demographics_views.png", "Patient Age, Sex & AP/PA View Stratification Across Clinical Cohort"),
            ("docs/images/eda_pixel_histograms.png", "eda_pixel_histograms.png", "Normalized DICOM Pixel Intensity Distributions (Pneumonia vs. Non-Pneumonia)"),
        ],
    ),
    "hippovolume-3d-mri-alzheimer-pacs": (
        "HippoVolume — 3D U-Net Hippocampal MRI & Orthanc PACS Blueprint",
        [
            ("docs/images/volumetric_dice_and_jaccard.png", "volumetric_dice_and_jaccard.png", "Volumetric Dice (0.900) & Jaccard IoU Across Hippocampal Subfields"),
            ("docs/images/anterior_posterior_subfield_dice.png", "anterior_posterior_subfield_dice.png", "Per-Subject Anterior vs. Posterior Hippocampal Dice & Sensitivity Distribution"),
            ("docs/images/ohif_report_viewer.png", "ohif_report_viewer.png", "OHIF Clinical PACS Viewer Rendering Automated DICOM Secondary Capture Report"),
            ("docs/images/slicer_3d_overlay.png", "slicer_3d_overlay.png", "3D Slicer Sagittal/Coronal/Axial Hippocampal Mask Overlay"),
            ("docs/images/secondary_capture_report.png", "secondary_capture_report.png", "Automated DICOM Secondary Capture Volumetric Report Artifact"),
            ("docs/images/tensorboard_images_predictions.png", "tensorboard_images_predictions.png", "3D U-Net Axial Slice Segmentation Predictions vs. Ground Truth"),
            ("docs/images/tensorboard_scalars_loss.png", "tensorboard_scalars_loss.png", "TensorBoard Training Loss & Validation Dice Convergence"),
        ],
    ),
    "glycotrial-ehr-probabilistic-cohort-selector": (
        "GlycoTrial — Probabilistic TFP EHR Cohort Selection & Aequitas Fairness Blueprint",
        [
            ("docs/images/roc_auc_calibration_curve.png", "roc_auc_calibration_curve.png", "Hospitalization >=5d Eligibility ROC-AUC & Probability Calibration Curve"),
            ("docs/images/aequitas_disparity_audit.png", "aequitas_disparity_audit.png", "Aequitas Intersectional Fairness Disparity Audit Across Demographic Groups"),
            ("docs/images/epistemic_uncertainty_intervals.png", "epistemic_uncertainty_intervals.png", "TensorFlow Probability Aleatoric + Epistemic Uncertainty Intervals"),
            ("docs/images/predicted_los_vs_observed_cohort_gate.png", "predicted_los_vs_observed_cohort_gate.png", "Predicted Mean Length-of-Stay (>=5d Inclusion Gate) vs. Observed Stay"),
            ("docs/images/demographic_tpr_fpr_by_race_sex.png", "demographic_tpr_fpr_by_race_sex.png", "Subgroup True Positive & False Positive Rate Audit by Race and Sex"),
            ("docs/images/tfp_training_loss_and_mae.png", "tfp_training_loss_and_mae.png", "Variational Negative Log-Likelihood & Mean Absolute Error Convergence"),
        ],
    ),
    "cardiowave-ppg-imu-pulse-estimator": (
        "CardioWave — Motion-Compensated PPG+IMU Pulse Rate Estimator Blueprint",
        [
            ("docs/images/troika_12_trial_mae.png", "troika_12_trial_mae.png", "TROIKA 12-Trial Motion-Compensated Heart Rate MAE (4.67 BPM @ 90% Avail.)"),
            ("docs/images/troika_confidence_gating_gains.png", "troika_confidence_gating_gains.png", "Per-Trial Spectral Confidence Gating MAE Reduction vs. 15 BPM Clinical Floor"),
            ("docs/images/error_vs_availability.png", "error_vs_availability.png", "Error-vs-Availability Operating Curve (Confidence Threshold Sweep)"),
            ("docs/images/cast_resting_hr_by_age_sex.png", "cast_resting_hr_by_age_sex.png", "1,537-Subject CAST Resting Heart Rate Stratification by Age & Sex"),
            ("docs/images/ppg_mechanics.png", "ppg_mechanics.png", "Optical PPG & 3-Axis Accelerometer Motion-Artifact Spectral Separation"),
            ("docs/images/troika_unit_test_passed.png", "troika_unit_test_passed.png", "Verified 0.71 BPM Deterministic Signal-Processing Unit Test Proof"),
        ],
    ),
    "vigilantrx-faers-pharmacovigilance-agents": (
        "VigilantRx — openFDA FAERS Multi-Agent Pharmacovigilance Blueprint",
        [
            ("docs/images/faers_ror_forest_plot.png", "faers_ror_forest_plot.png", "openFDA FAERS Reporting Odds Ratio (ROR = 86.28) Forest Plot with 95% CI"),
            ("docs/images/cross_drug_disproportionality_matrix.png", "cross_drug_disproportionality_matrix.png", "Cross-Drug FAERS Disproportionality Matrix (Montelukast, Metformin, Atorvastatin)"),
            ("docs/images/qc_feedback_convergence.png", "qc_feedback_convergence.png", "QC Critic Feedback Convergence (Zero Hallucinated Metrics Across Audit Runs)"),
        ],
    ),
    "mediscout-confidence-gated-pubmed-rag": (
        "MediScout — Epistemic Confidence-Gated PubMed Repurposing RAG Blueprint",
        [
            ("docs/images/tau_calibration_separation.png", "tau_calibration_separation.png", "Epistemic Confidence Gate (tau = 0.66) In-Corpus vs. Abstention Separation"),
            ("docs/images/cross_indication_evidence_matrix.png", "cross_indication_evidence_matrix.png", "4-Indication Confidence Gate & Deterministic Evidence Yield (Glioblastoma, NASH, PD, EDS)"),
            ("docs/images/repurposing_guardrail_funnel.png", "repurposing_guardrail_funnel.png", "PMID Grounding & Single-Substance Verification Guardrail Funnel"),
        ],
    ),
    "repurposetx-chembl-evaluator-optimizer": (
        "RepurposeTx — ChEMBL Evaluator-Optimizer Drug Repurposing Blueprint",
        [
            ("docs/images/evaluator_optimizer_iterations.png", "evaluator_optimizer_iterations.png", "Evaluator-Optimizer Convergence Across ChEMBL + openFDA Refinement Loops"),
            ("docs/images/tmem97_candidate_scores.png", "tmem97_candidate_scores.png", "TMEM97 / NASH Candidate Composite Ranking & Evidence Breakdown"),
            ("docs/images/chembl_potency_phase_safety_matrix.png", "chembl_potency_phase_safety_matrix.png", "pChEMBL Potency (8.09–9.92) x Max Clinical Phase x FAERS Safety Gate"),
        ],
    ),
    "orphanmatch-clinvar-trial-multiagent": (
        "OrphanMatch — ClinVar, gnomAD & ClinicalTrials.gov Multi-Agent Blueprint",
        [
            ("docs/images/variant_prioritization_scores.png", "variant_prioritization_scores.png", "ClinVar Pathogenicity + gnomAD Rare Allele Frequency Prioritization Scores"),
            ("docs/images/clinvar_af_pathogenicity_landscape.png", "clinvar_af_pathogenicity_landscape.png", "Cohort Variant Eligibility Landscape (TTR Val122Ile & LRRK2 G2019S Matched)"),
            ("docs/images/agent_audit_span_waterfall.png", "agent_audit_span_waterfall.png", "Deterministic Multi-Agent Audit Span & Tool Execution Waterfall"),
        ],
    ),
    "voxcoach-multimodal-coaching-simulator": (
        "VoxCoach — Zero-Trust 4-Modality Coaching & Guardrail Architecture Blueprint",
        [
            ("docs/images/01_multimodal_eval_and_latency_scorecard.png", "eval_scorecard.png", "Multimodal Evaluation Flag Accuracy (100% Txt/Img/Aud) & Endpoint Latency Scorecard"),
            ("docs/screenshots/03_gradio_audio_pii_moderation.png", "gradio_audio_pii.png", "Gradio 5 Live Audio ASR Transcription & Spoken SSN/DOB PII Guardrail"),
            ("docs/screenshots/07_phoenix_multimodal_trace_tree.png", "phoenix_trace_tree.png", "Arize Phoenix 5-Turn Multimodal OpenTelemetry Trace Tree (:6006)"),
            ("docs/screenshots/01_gradio_multimodal_welcome_and_image.png", "gradio_welcome_image.png", "Gradio 5 Multimodal Cockpit: Image Quality & Content Safety Inspection"),
            ("docs/screenshots/02_gradio_flagged_text_guardrail.png", "gradio_flagged_text.png", "Pre-Inference HTTPBearer Text Guardrail Blocking Adversarial Customer Tone"),
            ("docs/screenshots/05_fastapi_swagger_openapi_docs.png", "fastapi_swagger_docs.png", "FastAPI (:8000) HTTPBearer Guardrail Microservice OpenAPI Specification"),
            ("docs/screenshots/08_phoenix_audio_span_inspector.png", "phoenix_audio_span.png", "Arize Phoenix Audio Span Inspector Showing ASR + PII Redaction Latency"),
        ],
    ),
    "aeroarchive-spaceflight-rag-eval-engine": (
        "AeroArchive — Spaceflight Telemetry RAG & Async RAGAS Architecture Blueprint",
        [
            ("docs/images/ragas_benchmark_scores.png", "ragas_benchmark_scores.png", "Async RAGAS v0.4.3 Benchmark (0.9861 Context Precision · 0.9583 Faithfulness)"),
            ("docs/images/corpus_chunk_distribution.png", "corpus_chunk_distribution.png", "8,046 Sentence-Aligned ChromaDB Chunks Across Apollo 11, Apollo 13 & Challenger"),
            ("docs/images/01_apollo11_rag_chat_and_sources.png", "01_apollo11_rag_chat_and_sources.png", "Streamlit Live RAG Cockpit: Apollo 11 Grounded Citations & Source Excerpts"),
            ("docs/images/02_apollo13_multiturn_mission_filter.png", "02_apollo13_multiturn_mission_filter.png", "Query-Inferred Single-Mission Metadata Routing on Apollo 13 Telemetry"),
            ("docs/images/03_challenger_grounded_analysis.png", "03_challenger_grounded_analysis.png", "Challenger (STS-51L) Epistemic Grounded Technical Failure Analysis"),
        ],
    ),
    "nexushub-autonomous-knowledge-agent": (
        "NexusHub — Multi-Agent FastMCP & Hybrid RAG Architecture Blueprint",
        [
            ("docs/images/01_scenario_routing_scorecard.png", "01_scenario_routing_scorecard.png", "7-Scenario Multi-Agent Routing & Tier-2 Escalation Scorecard (14/14 Pytest)"),
            ("docs/images/02_hybrid_rag_and_memory_telemetry.png", "02_hybrid_rag_and_memory_telemetry.png", "Calibrated Hybrid RAG Confidence Gate (tau = 0.55) & Dual-SQLite Memory Telemetry"),
            ("docs/images/03_ticket_channel_and_kb_coverage.png", "03_ticket_channel_and_kb_coverage.png", "Persisted Support Ticket Status, Issue Taxonomy & 16-Article KB Snapshot"),
        ],
    ),
    "gridpulse-energy-advisor-agent": (
        "GridPulse — LangGraph Smart-Home Energy & Solar Optimization Blueprint",
        [
            ("docs/images/01_eval_ablation_comparison.png", "01_eval_ablation_comparison.png", "Eval-Driven Ablation Comparison (83.3% -> 100.0% Pass Rate · +25.0 pp Tool Recall)"),
            ("docs/images/02_scenario_scorecard_heatmap.png", "02_scenario_scorecard_heatmap.png", "12-Scenario Multi-Dimensional Evaluation Scorecard Heatmap (95.8% Combined)"),
            ("docs/images/03_energy_solar_tou_profile.png", "03_energy_solar_tou_profile.png", "24-Hour Solar PV Irradiance, Load & Dynamic TOU Tariff Optimization Profile"),
            ("docs/images/04_ev_battery_arbitrage_savings.png", "04_ev_battery_arbitrage_savings.png", "SQLite Telemetry Breakdown (2,208 Usage Rows): kWh & TOU Cost by Device Class"),
        ],
    ),
}


def main() -> None:
    data = json.loads(PORTFOLIO_JSON.read_text(encoding="utf-8"))
    by_slug = {s["slug"]: s for s in data["systems"]}

    updated = 0
    for slug, (bp_caption, items) in RECENT_GALLERIES.items():
        sys_obj = by_slug.get(slug)
        if not sys_obj:
            print(f"[WARN] Missing slug in portfolio.json: {slug}")
            continue

        repo_dir = SHOWCASE_ROOT / slug
        site_chart_dir = CHARTS_ROOT / slug
        site_chart_dir.mkdir(parents=True, exist_ok=True)

        gallery = [{"caption": bp_caption, "url": sys_obj["primaryImage"]}]
        for repo_rel, site_name, caption in items:
            src = repo_dir / repo_rel
            if not src.exists():
                raise FileNotFoundError(f"Missing chart asset in {slug}: {src}")
            dst = site_chart_dir / site_name
            shutil.copy2(src, dst)
            gallery.append({
                "caption": caption,
                "url": f"assets/telemetry/charts/{slug}/{site_name}",
            })

        sys_obj["gallery"] = gallery
        updated += 1
        print(f"  [SYNC] {slug}: {len(gallery)} total visuals wired locally")

    PORTFOLIO_JSON.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Updated {updated} recent systems in {PORTFOLIO_JSON}")


if __name__ == "__main__":
    main()
