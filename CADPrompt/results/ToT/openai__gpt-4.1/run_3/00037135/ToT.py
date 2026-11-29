import cadquery as cq
import math

# Define the points for the 'h'-like polyline (in meters)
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
    (-0.05430806, 0.05735744)  # Closing point
]

# Start a 2D workplane on the XY plane
bench = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(0.1016)
)

# Scale the object
scale_factor = 7.38186180173805
bench = bench.scale((scale_factor, scale_factor, scale_factor))

# Rotate: first -90 deg about X, then -90 deg about Z
bench = bench.rotate((0, 0, 0), (1, 0, 0), -90)
bench = bench.rotate((0, 0, 0), (0, 0, 1), -90)

# Export to STL
bench.val().exportStl("ToT.stl")