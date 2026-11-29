import cadquery as cq

# Dimensions
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255

hole_length = 0.12897
hole_height = 0.479215
hole_clearance = 0.005463  # Space from bottom

# Sketch and extrude the main plate
plate = (
    cq.Workplane('XY')
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Calculate the position for the hole
# The hole is centered in width, and offset from the bottom by hole_clearance
hole_center_x = 0  # Centered on X
hole_center_y = 0  # Centered on Y
hole_center_z = -(plate_height / 2) + hole_clearance + (hole_height / 2)

# Cut the rectangular hole from the plate
result = (
    plate
    .faces('>Z')  # Select the top face for consistency
    .workplane(centerOption='CenterOfMass')
    .transformed(offset=(0, 0, -plate_height/2))  # Move to bottom face
    .center(hole_center_x, hole_center_y)
    .transformed(offset=(0, 0, hole_clearance + (hole_height / 2)))
    .rect(hole_length, hole_height)
    .cutBlind(-plate_height)
)

# Translate the entire part as specified
result = result.translate((-0.050509, -0.014477, 0.286873))

# Export the model as STL
result.val().exportStl("MCTS.stl")