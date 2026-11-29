import cadquery as cq

# Parameters
top_height = 0.204477
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088  # Note: Not directly used, but included for reference
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
extrude_length = 0.75

# Define the pentagon vertices as per description
# Order: top, middle left, bottom left, bottom right, middle right
points = [
    (0, top_height),
    (-mid_length/2 + mid_shift, 0),
    (-bottom_length/2 + bottom_shift, -bottom_height),
    (bottom_length/2 + bottom_shift, -bottom_height),
    (mid_length/2 + mid_shift, 0)
]

# Build the pentagonal prism
result = (
    cq.Workplane('XY')
      .polyline(points)
      .close()
      .extrude(extrude_length)
)

# Export as STL
result.val().exportStl("CoT.stl")
