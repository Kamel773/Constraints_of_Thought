import cadquery as cq
import math

# Polyline points for the 'h'-shaped bench (in meters)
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

# Create the sketch on the XY plane
bench = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(0.1016)  # Extrude along Z by 0.1016 meters (101.6mm)
)

# Scale factor
scale_factor = 7.38186180173805
bench = bench.scale((scale_factor, scale_factor, scale_factor))

# Rotate -90 deg around X, then -90 deg around Z
bench = bench.rotate((0,0,0), (1,0,0), -90)
bench = bench.rotate((0,0,0), (0,0,1), -90)

# Export as STL
bench.val().exportStl("ToT.stl")