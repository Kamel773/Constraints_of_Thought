import cadquery as cq
import math

# Define the points for the 'h' shape
dxf_points = [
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

# Create the sketch and close it
bench_profile = (
    cq.Workplane('XY')
    .polyline(dxf_points)
    .close()
)

# Extrude the profile
extruded = bench_profile.extrude(0.1016)

# Scale the bench (Shape.scale expects a single float, for uniform scaling)
scale_factor = 7.38186180173805
scaled = extruded.val().scale(scale_factor)

# Rotate first by -90 deg about X, then by -90 deg about Z
rotated = (
    scaled.rotate((0,0,0), (1,0,0), -90)
          .rotate((0,0,0), (0,0,1), -90)
)

# Export to STL (.val() to get the Shape object)
rotated.val().exportStl("ToT.stl")