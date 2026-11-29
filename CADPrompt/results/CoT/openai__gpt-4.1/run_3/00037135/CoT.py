import cadquery as cq
import math

# Step 1: Define the points for the 'h' shape polyline (in meters)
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
    (-0.05430806, 0.05735744) # Closing the loop
]

# Step 2: Create a 2D sketch on the XY plane and make the closed polyline
bench_sketch = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Step 3: Extrude the sketch along the Z-axis by 0.1016 meters
bench_3d = bench_sketch.extrude(0.1016)

# Step 4: Scale the entire object by 7.38186180173805
scale_factor = 7.38186180173805
# CadQuery's scale method is not available on Workplane, but can use scale of Shape (Solid)
bench_scaled = bench_3d.val().scale(scale_factor)

# Step 5: Rotate -90 deg around X, then -90 deg around Z
bench_rotated = (
    cq.Workplane(obj=bench_scaled)
    .rotate((0,0,0), (1,0,0), -90)
    .rotate((0,0,0), (0,0,1), -90)
)

# Step 6: Export as STL
bench_rotated.val().exportStl("CoT.stl")
