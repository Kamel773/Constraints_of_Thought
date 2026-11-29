import cadquery as cq

# Parameters
total_base_length = 0.676776
profile_height = 0.135891  # Highest peak
base_y = 0.0
profile_width = 0.20312
extrude_depth = 0.75
translate_x = -0.349931

# Key profile points (from left to right)
# (x, y) coordinates for 2D profile (front view)
# Points: base left, peak1, trough1, peak2 (center), trough2, peak3, base right
points = [
    (0.0, base_y),                            # base left
    (0.0, 0.102138),                          # peak 1
    (0.220928, 0.059507),                     # trough 1
    (0.338388, 0.135891),                     # peak 2 (center, equilateral)
    (0.460528, 0.05773),                      # trough 2
    (0.59335, 0.089704),                      # peak 3
    (total_base_length, base_y)               # base right
]

# To avoid the error, polyline must not have consecutive duplicate points.
# So ensure we only have each point once, and use .close() to close the shape.

# Create 2D profile, then extrude
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_depth)
    .translate((translate_x, 0, 0))
)

result.val().exportStl("CoT.stl")
