import cadquery as cq

# Trapezium base parameters
base_length = 0.495408   # bottom length
top_length = 0.148743    # top length
height = 0.233091        # vertical distance between top and bottom
width = 0.744939         # prism extrusion width

# Calculate half-widths for centering
half_base = base_length / 2
half_top = top_length / 2
half_height = height / 2

# Trapezium vertices, centered at (0,0)
points = [
    (-half_base, -half_height),   # bottom left
    (half_base, -half_height),    # bottom right
    (half_top, half_height),      # top right
    (-half_top, half_height)      # top left
]

# Build the 3D prism
result = (
    cq.Workplane("XY")
      .polyline(points)
      .close()
      .extrude(width, both=True)
)

# Export to STL
result.val().exportStl("CoT.stl")
