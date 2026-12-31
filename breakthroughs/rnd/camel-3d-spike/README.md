# camel-3d

camel-3d decides the orientation of four points in three-dimensional space — the
sign of the tetrahedron volume determinant — for points with integer
coordinates. A fast floating-point filter with a certified error bound decides
most queries; anything the filter cannot decide falls through to an exact
integer expansion that never rounds. When even the exact result cannot fit in
a 128-bit integer, the library reports that instead of guessing. No
dependencies, no unsafe code.
