import cadquery as cq

# Parameters
prism_length = 1.0
prism_width = 0.1
prism_height = 1.25

hole_length = 0.5
hole_width = 0.1  # matches prism width
hole_height = 0.075
hole_bottom_padding = 0.25  # distance from base to bottom of hole

# Create the main prism
result = (
    cq.Workplane("XY")
    .rect(prism_length, prism_width)
    .extrude(prism_height)
)

# Calculate hole position: horizontally centered, vertically at 0.25 units above base
hole_center_z = hole_bottom_padding + hole_height / 2.0

# Cut the rectangular hole
result = (
    result.faces("<Z")  # bottom face
    .workplane(centerOption="CenterOfBoundBox")
    .center(0, 0)  # horizontally center
    .transformed(offset=(0, 0, hole_center_z))
    .rect(hole_length, hole_width)
    .cutBlind(-hole_height)
)

# Translate the result slightly for visualization
result = result.translate((0, 0, 0.2))

# Export as STL
result.val().exportStl("MCTS.stl")