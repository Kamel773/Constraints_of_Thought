import cadquery as cq

# Rectangle dimensions
length = 0.875
width = 0.15
height = 1.5
fillet_radius = 0.25
hole_diameter = 0.3
hole_radius = hole_diameter / 2
hole_padding = -0.639071  # Padding to shift holes beyond the nominal rectangle

# Get rectangle corners (for filleting and hole placement)
half_length = length / 2
half_width = width / 2

# Fillet the two top edge corners
# Correction: Fillet should be applied after extrusion to a solid (edges), not vertices of a 2D sketch
solid = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Select the two top vertical edges to fillet
# The top face is >Z, its two long edges are parallel to X (sorted by Y)
top_fillet = solid.edges(
    "|Z and (>Y or <Y)"
).fillet(fillet_radius)

# Calculate positions for the two holes
hole_y = half_width  # y position (top edge)
hole1_x = -half_length + hole_padding  # left hole
hole2_x = +half_length - hole_padding  # right hole

# Drill the two holes from the top face
result = (
    top_fillet
    .faces('>Z')
    .workplane()
    .pushPoints([(hole1_x, hole_y), (hole2_x, hole_y)])
    .hole(hole_diameter)
)

# Export the result as STL
result.val().exportStl("CoT.stl")
