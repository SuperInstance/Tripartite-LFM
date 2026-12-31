// Night-reverify probe: phi-lattice PentagonWindow::accepts boundary semantics.
// Docstring (window.rs:101-102): "Points on the boundary are considered
// inside (closed window)." This probe checks that claim at a vertex and an
// edge midpoint, and measures the ulp fuzz of the effective boundary.
use phi_lattice::coord::InternalCoord;
use phi_lattice::window::PentagonWindow;

fn main() {
    let w = PentagonWindow::unit();
    let verts = w.vertices();
    let v0 = verts[0]; // angle 0 -> (radius*1, radius*0), on the boundary
    println!("radius = {}, vertex0 = ({}, {})", w.radius, v0.0, v0.1);

    let a_vertex = w.accepts(InternalCoord { x: v0.0, y: v0.1 });
    println!("accepts(vertex0)            = {}  (docs say boundary INSIDE)", a_vertex);

    // edge v0->v1 midpoint: mathematically on edge e0
    let v1 = verts[1];
    let mx = (v0.0 + v1.0) / 2.0;
    let my = (v0.1 + v1.1) / 2.0;
    let a_edge = w.accepts(InternalCoord { x: mx, y: my });
    println!("accepts(edge v0-v1 midpoint) = {}  (math: on boundary)", a_edge);

    // recompute the ray-cross x for the midpoint's y and compare ulps
    let t = (my - v0.1) / (v1.1 - v0.1);
    let x_cross = v0.0 + t * (v1.0 - v0.0);
    let diff_ulp = (x_cross.to_bits().wrapping_sub(mx.to_bits())) as i64;
    println!("x_cross(mid.y) = {}, midpoint.x = {}, diff = {} ulp", x_cross, mx, diff_ulp);

    // control: origin must be inside
    println!("accepts(origin)             = {}  (must be true)", w.accepts(InternalCoord { x: 0.0, y: 0.0 }));

    // ulp scan along y = 0 approaching the vertex from inside
    let mut x = v0.0;
    let mut first_true: Option<f64> = None;
    for k in 0..8 {
        let xx = f64::from_bits(v0.0.to_bits() - k); // k ulps below the vertex
        let a = w.accepts(InternalCoord { x: xx, y: v0.1 });
        println!("  x = v0 - {} ulp: accepts = {}", k, a);
        if a && first_true.is_none() { first_true = Some(xx); }
    }
    match first_true {
        Some(xt) => println!("effective boundary at y=0 is OPEN: first accept {} ulp inside (vertex itself rejected = {})", 0, !a_vertex),
        None => println!("no accept found within 8 ulp inside at y=0"),
    }
    let _ = x;
}
