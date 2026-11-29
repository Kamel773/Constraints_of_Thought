import cadquery as cq

# Parameters
tag_length = 1.08869
tag_width = 0.870954
tag_height = 0.108869
fillet_radius = 0.108873  # Fillet radius must be less than or equal to half the tag height
cutout_diameter = 0.195965
cutout_radius = cutout_diameter / 2
cutout_offset_left = 0.228625

# Start a workplane at Z=0
result = (
    cq.Workplane("XY")
    .rect(tag_length, tag_width)
    .extrude(tag_height)
)

# Apply fillet to the vertical side edges (along Z)
# Use '|Z' to select vertical edges (extruded edges)
# The fillet radius must be no more than half the tag height or width
result = (
    result
    .edges("|Z")
    .fillet(fillet_radius)
)

# Determine the position for the circular cutout:
cutout_center_x = -tag_length / 2 + cutout_offset_left
cutout_center_y = tag_width / 2 - fillet_radius - cutout_radius
# Z is at top face

result = (
    result
    .faces(">Z")  # Top face
    .workplane(centerOption="CenterOfMass")
    .center(cutout_center_x, cutout_center_y)
    .hole(cutout_diameter)
)

# Export to STL
result.val().exportStl("CoT.stl")
