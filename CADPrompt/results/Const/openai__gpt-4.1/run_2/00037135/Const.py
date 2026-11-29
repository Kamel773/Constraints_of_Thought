import cadquery as cq
import math

# Step 1: Define the closed polyline in the X-Y plane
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

# Start a 2D workplane on the XY plane and create the closed polyline
bench_profile = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Step 2: Extrude the closed sketch along the Z-axis by 0.1016 meters
bench_solid = bench_profile.extrude(0.1016)

# Step 3: Uniformly scale the object by the given factor
scale_factor = 7.38186180173805
# The scale() method on OCC shapes only takes one positional argument (a float or tuple)
bench_scaled = bench_solid.val().scale(scale_factor)

# Step 4: Rotate by -90 degrees around the X-axis
bench_rot1 = bench_scaled.rotate((0,0,0), (1,0,0), -90)

# Step 5: Rotate by -90 degrees around the Z-axis
bench_final = bench_rot1.rotate((0,0,0), (0,0,1), -90)

# Export as STL
bench_final.exportStl("Const.stl")