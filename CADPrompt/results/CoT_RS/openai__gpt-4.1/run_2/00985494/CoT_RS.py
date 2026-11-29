import cadquery as cq

# Trapezium base parameters
bottom_length = 0.495408
top_length = 0.148743
height = 0.233091
width = 0.744939

# Calculate half-widths
half_bottom = bottom_length / 2
half_top = top_length / 2
half_height = height / 2

# Define the four vertices of the trapezium, centered at the origin
points = [
    (-half_bottom, -half_height),  # Bottom left
    (half_bottom, -half_height),   # Bottom right
    (half_top, half_height),       # Top right
    (-half_top, half_height)       # Top left
]

# Create the trapezium and extrude
result = (
    cq.Workplane("XY")
      .polyline(points)
      .close()
      .extrude(width, both=True)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
