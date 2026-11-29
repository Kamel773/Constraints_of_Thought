import cadquery as cq

# Dimensions
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255

hole_length = 0.12897
hole_height = 0.479215
hole_clearance = 0.005463  # Space from bottom of plate to bottom of hole

# Step 1 & 2: Create the main plate
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Step 3: Position for the hole sketch
# The hole is on the bottom face, inset from the bottom by hole_clearance
# Calculate bottom face center
hole_center_y = 0  # Centered in width
hole_center_x = 0  # Centered in length
# For Z: bottom of plate + hole_clearance + (hole_height / 2)
hole_center_z = -plate_height/2 + hole_clearance + hole_height/2

# Project to the bottom face and position the hole
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .center(hole_center_x, hole_center_y)
    .transformed(offset=(0, 0, hole_clearance + hole_height/2))
    .rect(hole_length, hole_height)
    .cutBlind(-plate_height)  # Negative to cut through the plate
)

# Step 4: Translate the entire part
result = result.translate((-0.050509, -0.014477, 0.286873))

# Export as STL
result.val().exportStl("MCTS.stl")