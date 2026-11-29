import cadquery as cq

# Parameters (in meters)
base_width = 0.767871
# This is the bottom base width
top_width = 1.04978
# This is the top base width
height = 0.576632
length = 0.012814

# Create 2D isosceles trapezoid profile on XY plane, centered at origin
offset_x = (top_width - base_width) / 2
points = [
    (-base_width/2, -height/2),  # bottom left
    (base_width/2, -height/2),   # bottom right
    (top_width/2, height/2),     # top right
    (-top_width/2, height/2)     # top left
]

# Build the 2D profile and extrude along Z
trapezoid = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(length, both=True)  # Centered extrusion along Z
)

# (Optional) Rotate for proper orientation if needed.
# For example, rotate 90 deg around X-axis to stand up along YZ:
# trapezoid = trapezoid.rotate((0,0,0), (1,0,0), 90)

# (Optional) Translate as required. For example, move along axes:
# trapezoid = trapezoid.translate((dx, dy, dz))

# Export to STL
trapezoid.val().exportStl("CoT.stl")
