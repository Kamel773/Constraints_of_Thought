import cadquery as cq

# Dimensions
length = 0.21429
width = 0.75
height = 0.21429
hole_diameter = 0.05371
hole_radius = hole_diameter / 2
edge_padding = 0.048699

# Create the box
box = cq.Workplane("XY").box(length, width, height)

# Calculate Y position for holes (centered along width)
hole_y = 0  # since the box is centered, y=0 is the center

# Calculate X positions for holes (from center)
hole1_x = -(length / 2) + edge_padding
hole2_x = (length / 2) - edge_padding

# Both holes will be drilled through the box
result = (
    box
    .faces(">Z")
    .workplane()
    .pushPoints([(hole1_x, hole_y), (hole2_x, hole_y)])
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("ToT.stl")