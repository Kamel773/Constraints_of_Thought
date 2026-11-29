import cadquery as cq
import math

# Step 1: Define the 'h' shaped polyline points (in meters)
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

# Step 2: Sketch the polyline, close it, and extrude
bench = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(0.1016)  # Extrude along Z by 0.1016 m
)

# Step 3: Scale the object by the given factor
scale_factor = 7.38186180173805
bench = bench.val().scale(scale_factor)

# Step 4: Rotate by -90 deg around X, then -90 deg around Z
deg2rad = math.pi / 180
bench = bench.rotate((0, 0, 0), (1, 0, 0), -90)  # -90 deg X-axis
bench = bench.rotate((0, 0, 0), (0, 0, 1), -90)  # -90 deg Z-axis

# Step 5: Export to STL
bench.exportStl("CoT.stl")
