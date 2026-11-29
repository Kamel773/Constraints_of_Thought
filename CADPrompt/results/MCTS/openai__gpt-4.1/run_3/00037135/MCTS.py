import cadquery as cq
import math

# Define the sequence of points for the 'h' shape polyline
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

# 1. Sketch the closed polyline on the X-Y plane
bench = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# 2. Extrude the closed polyline along Z-axis by 0.1016 meters
bench = bench.extrude(0.1016)

# 3. Scale the entire object uniformly by the given factor
scale_factor = 7.38186180173805
# CadQuery does not support .scale() on Workplane, use Scale transformation on each Solid
bench = bench.val().scale(scale_factor)

# 4. Rotate: first by -90 degrees around X-axis, then by -90 degrees around Z-axis
bench = bench.rotate((0,0,0), (1,0,0), -90)
bench = bench.rotate((0,0,0), (0,0,1), -90)

# Export the result as STL
bench.exportStl("MCTS.stl")