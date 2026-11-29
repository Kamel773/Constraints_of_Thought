import cadquery as cq
import math

# Define the polyline points for the 'h' shape
points = [
    (-0.05430806, 0.05735744),
    (-0.05430806, -0.05851911),
    (-0.04704762, -0.05851911),
    (-0.0383351, -0.00217813),
    (0.00232334, -0.00217813),
    (0.0116167, -0.06200412),
    (0.01742505, -0.06200412),
    (0.01452087, 0.01030982),
    (-0.02875133, 0.01030982),
    (-0.0450147, 0.05735744),
    (-0.05430806, 0.05735744)
]

# Step 1: Sketch the closed polyline on the X-Y plane
bench_sketch = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Step 2: Extrude the closed sketch along the Z-axis by 0.1016 meters
bench_3d = bench_sketch.extrude(0.1016)

# Step 3: Scale the entire object uniformly
scale_factor = 7.38186180173805
# Correct usage: scale() takes one argument for uniform scaling
bench_scaled = bench_3d.val().scale(scale_factor)

# Step 4: Rotate the object: first -90 deg around X, then -90 deg around Z
bench_rotated = (
    cq.Workplane(obj=bench_scaled)
    .rotate((0, 0, 0), (1, 0, 0), -90)
    .rotate((0, 0, 0), (0, 0, 1), -90)
)

# Export the result to STL
bench_rotated.val().exportStl("MCTS.stl")