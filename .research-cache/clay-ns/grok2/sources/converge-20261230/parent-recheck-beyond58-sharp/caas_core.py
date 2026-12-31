"""Bridge between Pydantic API models and conservation-spectral-python SDK."""

from __future__ import annotations

import numpy as np

from conservation_spectral import (
    TensionGraph,
    analyze,
    spectral_fingerprint,
    spectral_fingerprint_hash,
    compare_fingerprints,
    eigendecompose,
    build_laplacian,
)
from conservation_spectral.fingerprint import SpectralFingerprint

from .models import (
    GraphInput,
    ConservationOutput,
    ConservationRatioOutput,
    AnomalyOutput,
    FingerprintOutput,
    FingerprintHashOutput,
    ComparisonOutput,
)


def build_graph(data: GraphInput) -> TensionGraph:
    """Convert API GraphInput into a TensionGraph."""
    graph = TensionGraph(directed=True)

    # Add vertices
    for v in data.vertices:
        graph.add_vertex(v.id)

    # Add edges
    for e in data.edges:
        graph.add_edge(e.source, e.target, e.weight)

    # Set attributes if provided
    attrs = [v.attribute for v in data.vertices]
    if any(a is not None for a in attrs):
        # Fill Nones with 0.0
        arr = np.array([a if a is not None else 0.0 for a in attrs], dtype=np.float64)
        graph.set_attribute("default", arr)

    return graph


def _fingerprint_to_output(fp: SpectralFingerprint) -> FingerprintOutput:
    return FingerprintOutput(
        eigenvalue_histogram=fp.eigenvalue_histogram.tolist(),
        spectral_entropy=fp.spectral_entropy,
        effective_dimension=fp.effective_dimension,
        gap_profile=fp.gap_profile.tolist() if len(fp.gap_profile) > 0 else [],
        conservation_profile=fp.conservation_profile.tolist() if len(fp.conservation_profile) > 0 else [],
    )


def run_analyze(data: GraphInput) -> ConservationOutput:
    """Run full conservation analysis on a graph."""
    graph = build_graph(data)
    report = analyze(graph, attribute_name="default")

    return ConservationOutput(
        ratios=[
            ConservationRatioOutput(
                eigenvector_index=r.eigenvector_index,
                eigenvalue=r.eigenvalue,
                ratio=r.ratio,
                attribute_name=r.attribute_name,
            )
            for r in report.ratios
        ],
        anomalies=[
            AnomalyOutput(
                vertex_id=a.vertex_id,
                eigenvector_index=a.eigenvector_index,
                deviation=a.deviation,
                anomaly_type=a.anomaly_type.value,
                description=a.description,
            )
            for a in report.anomalies
        ],
        spectral_gap=report.spectral_gap,
        cheeger_constant=report.cheeger_constant,
        fingerprint=_fingerprint_to_output(report.fingerprint),
    )


def run_fingerprint(data: GraphInput) -> FingerprintHashOutput:
    """Compute spectral fingerprint for a graph."""
    graph = build_graph(data)
    lap = build_laplacian(graph)
    eigen = eigendecompose(lap)

    fp = spectral_fingerprint(eigen)
    fp_hash = spectral_fingerprint_hash(eigen.eigenvalues)

    return FingerprintHashOutput(
        hash=fp_hash,
        spectral_entropy=fp.spectral_entropy,
        effective_dimension=fp.effective_dimension,
        eigenvalue_histogram=fp.eigenvalue_histogram.tolist(),
    )


def run_compare(graph_a_data: GraphInput, graph_b_data: GraphInput) -> ComparisonOutput:
    """Compare two graphs by spectral fingerprints."""
    graph_a = build_graph(graph_a_data)
    graph_b = build_graph(graph_b_data)

    # Analyze both
    report_a = analyze(graph_a, attribute_name="default")
    report_b = analyze(graph_b, attribute_name="default")

    # Compare fingerprints
    similarity = compare_fingerprints(report_a.fingerprint, report_b.fingerprint)

    # Eigenvalue distance (L2 norm of sorted eigenvalue differences)
    evals_a = report_a.fingerprint.eigenvalue_histogram
    evals_b = report_b.fingerprint.eigenvalue_histogram
    max_len = max(len(evals_a), len(evals_b))
    ea = np.pad(evals_a, (0, max_len - len(evals_a)))
    eb = np.pad(evals_b, (0, max_len - len(evals_b)))
    eigenvalue_distance = float(np.linalg.norm(ea - eb))

    return ComparisonOutput(
        similarity_score=similarity,
        eigenvalue_distance=eigenvalue_distance,
        fingerprint_match=similarity,
        graph_a_fingerprint=_fingerprint_to_output(report_a.fingerprint),
        graph_b_fingerprint=_fingerprint_to_output(report_b.fingerprint),
    )
