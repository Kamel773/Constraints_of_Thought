import cadquery as cq
from math import radians

# Step 1: Define the ordered list of 2D points for the 'h' shape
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
    (-0.05430806, 0.05735744)  # Closing the loop
]

# Step 2: Create a closed polyline (wire) from the defined points
bench_profile = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Step 3: Extrude the closed sketch along the Z-axis by 0.1016 meters
extrude_distance = 0.1016
bench_solid = bench_profile.extrude(extrude_distance)

# Step 4: Apply uniform scaling to the entire extruded shape
# Correct usage: scale expects a single float for uniform scaling
scale_factor = 7.38186180173805
bench_scaled_shape = bench_solid.val().scale(scale_factor)
bench_scaled = cq.Workplane("XY").newObject([bench_scaled_shape])

# Step 5: Rotate the scaled object by -90 degrees about the X-axis
bench_rot_x = bench_scaled.rotate((1,0,0), (0,0,0), -90)

# Step 6: Rotate the object by -90 degrees about the Z-axis
bench_rot_z = bench_rot_x.rotate((0,0,1), (0,0,0), -90)

# Export the final object
bench_rot_z.val().exportStl("Const.stl")