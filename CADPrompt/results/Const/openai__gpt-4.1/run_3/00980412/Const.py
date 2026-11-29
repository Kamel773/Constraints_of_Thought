import cadquery as cq

# Step 1: Define triangle dimensions
triangle_base = 0.037173
triangle_height = 0.759401
extrude_distance = 0.015931
# Choose a reasonable rack wall thickness (offset distance), much smaller than base/height
offset_distance = 0.005  # This value is arbitrary but << base/height and > 0

# Step 2: Define triangle vertices (right angle at origin)
outer_points = [
    (0, 0),
    (triangle_base, 0),
    (0, triangle_height),
    (0, 0)  # Close the loop for make_wire
]

# Step 3: Sketch outer triangle in XY plane using workplane (CadQuery 2.x API)
sketch = (
    cq.Workplane("XY")
    .polyline(outer_points)
    .close()
)

# Step 4: Offset inward to create hollow profile
# Negative offset to go inward
sketch = sketch.offset2D(-offset_distance)

# Step 5: Extrude the hollow triangular profile to thickness
result = sketch.extrude(extrude_distance)

# Export to STL
result.val().exportStl("Const.stl")