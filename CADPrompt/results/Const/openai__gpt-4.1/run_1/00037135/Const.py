import cadquery as cq
import math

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
    (-0.05430806, 0.05735744)  # Close the loop
]

# Step 2: Create the closed polyline in the XY plane
bench_sketch = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Step 3: Construct a planar face from the closed polyline
bench_face = bench_sketch

# Step 4: Extrude the face along the Z axis by 0.1016 m
extrude_length = 0.1016
bench_solid = bench_face.extrude(extrude_length)

# Step 5: Scale the solid uniformly by the given factor
scale_factor = 7.38186180173805
# The 'scale' method does not exist on Workplane, use 'scale' from Shape (object returned by .val())
bench_scaled = bench_solid.val().scale(scale_factor)
bench_scaled_wp = cq.Workplane(obj=bench_scaled)

# Step 6: Rotate -90 degrees around X-axis
bench_rotated_x = bench_scaled_wp.rotate((0, 0, 0), (1, 0, 0), -90)

# Step 7: Rotate -90 degrees around Z-axis
bench_final = bench_rotated_x.rotate((0, 0, 0), (0, 0, 1), -90)

# Export to STL
bench_final.val().exportStl("Const.stl")