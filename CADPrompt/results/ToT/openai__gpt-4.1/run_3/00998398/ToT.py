import cadquery as cq

# Parameters
top_height = 0.204477
mid_length = 0.234841
mid_height = 0.280088  # Not directly used as a coordinate
mid_shift = 0.004644
bottom_length = 0.11742
bottom_height = 0.279461
bottom_shift = 0.002349
extrude_length = 0.75

# Define the 5 points of the pentagon (irregular)
p0 = (0, top_height)  # Top vertex
p1 = (-mid_length/2 + mid_shift, 0)  # Middle left
p2 = (-bottom_length/2 + bottom_shift, -bottom_height)  # Bottom left
p3 = (bottom_length/2 + bottom_shift, -bottom_height)  # Bottom right
p4 = (mid_length/2 + mid_shift, 0)  # Middle right

# List of points in order
pent_points = [p0, p1, p2, p3, p4]

# Create the base sketch
result = (
    cq.Workplane("XY")
    .polyline(pent_points)
    .close()
    .extrude(extrude_length)
)

# Export as STL
result.val().exportStl("ToT.stl")