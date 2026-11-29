import cadquery as cq

# Parameters
tag_length = 1.08869
tag_width = 0.870954
tag_thickness = 0.108869
corner_fillet = 0.217746
cutout_diameter = 0.195965
cutout_radius = cutout_diameter / 2
cutout_offset_left = 0.228625

# Create the base rectangle and extrude first (to create a solid)
tag = (
    cq.Workplane("XY")
    .rect(tag_length, tag_width)
    .extrude(tag_thickness)
)

# Apply fillet to the two top corners (must be done on a solid)
tag = tag.edges('>Y').vertices().fillet(corner_fillet)

# Position the circular cutout:
cutout_center_x = -tag_length / 2 + cutout_offset_left
cutout_center_y = tag_width / 2 - corner_fillet / 2  # Place close to the filleted edge

# Place the cutout at this position and cut through all
tag = (
    tag.faces('>Z')
    .workplane(centerOption="centerOfMass")
    .center(cutout_center_x, cutout_center_y)
    .hole(cutout_diameter)
)

# Export the result
tag.val().exportStl("MCTS.stl")