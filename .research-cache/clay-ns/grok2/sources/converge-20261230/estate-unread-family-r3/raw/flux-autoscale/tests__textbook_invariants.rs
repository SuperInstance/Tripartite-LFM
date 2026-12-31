use flux_autoscale::{Autoscaler, ScaleAction, StreamMetrics};
fn m(q: usize, bp: bool) -> Vec<StreamMetrics> {
    vec![StreamMetrics {
        stream_id: 0,
        queue_depth: q,
        throughput_ops_s: 0.0,
        latency_us: 0,
        backpressure: bp,
    }]
}
#[test]
fn backpressure_never_scales_down_at_max() {
    // Regression: at max with backpressure and empty queues, old code
    // fell through to ScaleDown.
    let mut s = Autoscaler::new(1, 1);
    s.update_metrics(m(0, true));
    assert_eq!(s.evaluate(), ScaleAction::Hold);
    assert_eq!(s.current_streams(), 1);
}
#[test]
fn scale_down_is_or_not_and() {
    // u = 0.1 < 0.2 but queue non-empty: still ScaleDown (README once said AND).
    let mut s = Autoscaler::new(1, 10);
    s.update_metrics(m(95, true));
    s.evaluate();
    assert_eq!(s.current_streams(), 2);
    s.update_metrics(m(10, false));
    assert_eq!(s.evaluate(), ScaleAction::ScaleDown);
}
#[test]
fn bounds_and_empty_metrics() {
    let mut s = Autoscaler::new(2, 3);
    assert_eq!(s.evaluate(), ScaleAction::Hold); // no metrics
    for _ in 0..5 {
        s.update_metrics(m(500, false));
        s.evaluate();
    }
    assert_eq!(s.current_streams(), 3);
    for _ in 0..5 {
        s.update_metrics(m(0, false));
        s.evaluate();
    }
    assert_eq!(s.current_streams(), 2);
}
