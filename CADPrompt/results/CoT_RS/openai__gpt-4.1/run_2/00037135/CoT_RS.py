import cadquery as cq
import math

# Define the polyline points for the 'h' shape (in meters)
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

# Create the 2D sketch
bench_profile = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Extrude along Z by 0.1016 meters
bench_3d = bench_profile.extrude(0.1016)

# Scale the bench by the given factor
scale_factor = 7.38186180173805
# CadQuery's scale expects a single float for uniform scaling or a tuple/list for non-uniform
# However, the OCC backend expects a single float for uniform scaling.
bench_scaled = bench_3d.val().scale(scale_factor)

# Wrap the scaled Solid back in a Workplane for further operations
bench_scaled_wp = cq.Workplane("XY").newObject([bench_scaled])

# Rotate: first -90 deg about X, then -90 deg about Z
bench_rotated = (
    bench_scaled_wp
    .rotate((0,0,0), (1,0,0), -90)
    .rotate((0,0,0), (0,0,1), -90)
)

# Export to STL
bench_rotated.val().exportStl("CoT_RS.stl")
