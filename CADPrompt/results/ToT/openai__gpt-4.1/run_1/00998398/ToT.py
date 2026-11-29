import cadquery as cq

# Parameters
top_height = 0.204477
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088  # Not directly used in points
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349
extrude_length = 0.75

# Define pentagon vertices (in XY plane)
pts = [
    (0, top_height),  # Top vertex
    (-mid_length/2 + mid_shift, 0),  # Middle left
    (-bottom_length/2 + bottom_shift, -bottom_height),  # Bottom left
    (bottom_length/2 + bottom_shift, -bottom_height),  # Bottom right
    (mid_length/2 + mid_shift, 0),  # Middle right
]

# Create the pentagon wire and face
pentagon = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_length)
)

# Export as STL
pentagon.val().exportStl("ToT.stl")