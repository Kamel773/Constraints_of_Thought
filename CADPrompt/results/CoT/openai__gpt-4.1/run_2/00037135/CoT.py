import cadquery as cq
import math

# Define the polyline points (in meters)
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

# Scaling factor
scale_factor = 7.38186180173805

# Start a 2D workplane
bench = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(0.1016)  # Extrude along Z by 0.1016 meters
)

# Apply scaling using the scale method (single float for uniform scale)
bench_solid = bench.val().scale(scale_factor)

# Apply rotations
bench_solid = bench_solid.rotate((0,0,0), (1,0,0), -90)  # Rotate -90 degrees around X
bench_solid = bench_solid.rotate((0,0,0), (0,0,1), -90)  # Rotate -90 degrees around Z

# Export to STL (bench_solid is a Shape object -- no .val() needed)
bench_solid.exportStl("CoT.stl")
