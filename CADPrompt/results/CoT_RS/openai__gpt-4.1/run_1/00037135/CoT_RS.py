import cadquery as cq
import math

# Polyline points (in meters)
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
    (-0.05430806, 0.05735744)  # Closes the loop
]

# Create the 2D sketch
sketch = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Extrude along Z-axis by 0.1016 meters
bench = sketch.extrude(0.1016)

# Scale the object by the given factor
scale_factor = 7.38186180173805

# Use CQ's scale function: It exists on cq.Shape, not on Workplane. Use CQ's transformGeometry for scaling.
# Or directly scale the points before building.

# Approach: Scale points before constructing geometry
scaled_points = [(x*scale_factor, y*scale_factor) for (x,y) in points]

scaled_sketch = (
    cq.Workplane("XY")
    .polyline(scaled_points)
    .close()
)
bench = scaled_sketch.extrude(0.1016 * scale_factor)

# Rotate -90 deg around X, then -90 deg around Z
bench = (
    bench.rotate((0, 0, 0), (1, 0, 0), -90)
         .rotate((0, 0, 0), (0, 0, 1), -90)
)

# Export as STL
bench.val().exportStl("CoT_RS.stl")
