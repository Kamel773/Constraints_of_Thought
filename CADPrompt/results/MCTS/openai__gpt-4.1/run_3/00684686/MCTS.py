import cadquery as cq

# Plate dimensions
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255

# Inner rectangle (hole) dimensions
hole_length = 0.12897
hole_height = 0.479215
space_from_bottom = 0.005463

# Plate center is at (0,0), so half sizes:
plate_xmin = -plate_length / 2
plate_xmax = plate_length / 2
plate_ymin = -plate_width / 2
plate_ymax = plate_width / 2

# The bottom face of the plate is at z=0

# Compute the center position for the hole sketch, so that its bottom edge is 0.005463 above the plate's bottom edge (in Y direction)
hole_ymin = plate_ymin + space_from_bottom
hole_ymax = hole_ymin + hole_height
hole_ycenter = (hole_ymin + hole_ymax) / 2
hole_xcenter = 0  # Centered along X

# Build the plate
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Cut the hole from the bottom face
top_face = result.faces("<Z").workplane(origin=(0,0,0))

result = (
    result
    .faces("<Z")
    .workplane(centerOption='CenterOfMass')
    .center(hole_xcenter, hole_ycenter)
    .rect(hole_length, hole_height)
    .cutBlind(-plate_height)
)

# Apply translation to the whole part
result = result.translate((-0.050509, -0.014477, 0.286873))

# Export as STL
result.val().exportStl("MCTS.stl")