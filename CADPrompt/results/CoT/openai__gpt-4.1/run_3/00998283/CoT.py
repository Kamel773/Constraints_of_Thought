import cadquery as cq

# Trapezium dimensions
base_length = 0.3        # Bottom base
top_length = 0.225       # Top base
height = 0.1875          # Vertical height
extrude_length = 0.75    # Prism length

# Calculate half-widths for centering
half_base = base_length / 2
half_top = top_length / 2
half_height = height / 2

# Define the four points of the isosceles trapezium, centered at (0,0)
# Bottom base at y = -height/2, top base at y = +height/2
pts = [
    (-half_base, -half_height),   # Bottom left
    (half_base, -half_height),    # Bottom right
    (half_top,  half_height),     # Top right
    (-half_top,  half_height)     # Top left
]

# Create the sketch and extrude
result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_length)
)

# Export to STL
result.val().exportStl("CoT.stl")
