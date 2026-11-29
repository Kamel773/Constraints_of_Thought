import cadquery as cq
import math

# Define the points for the 'h' shape polyline (in meters)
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

# Step 1: Sketch the closed polyline on the XY plane
bench = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Step 2: Extrude the closed profile along Z by 0.1016 meters
bench = bench.extrude(0.1016)

# Step 3: Scale the entire solid uniformly using CQ's scale method on Shape, not on Workplane
scale_factor = 7.38186180173805
bench_shape = bench.val().scaled((scale_factor, scale_factor, scale_factor))
bench = cq.Workplane("XY").newObject([bench_shape])

# Step 4: Rotate first -90 deg about X, then -90 deg about Z
bench = (
    bench.rotate((0,0,0), (1,0,0), -90)
         .rotate((0,0,0), (0,0,1), -90)
)

# Export to STL
bench.val().exportStl("MCTS.stl")