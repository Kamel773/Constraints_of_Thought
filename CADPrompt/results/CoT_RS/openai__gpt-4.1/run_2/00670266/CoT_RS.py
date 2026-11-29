import cadquery as cq

# Parameters
tag_length = 1.08869
tag_width = 0.870954
tag_height = 0.108869
fillet_radius = 0.217746
cutout_diameter = 0.195965
left_offset = 0.228625

# Create the base rectangle
result = (
    cq.Workplane("XY")
    .rect(tag_length, tag_width)
    .extrude(tag_height)
)

# Fillet the top long edges (along the length)
# Identify the top face, then select its edges parallel to X (|Y selector)
# The error occurs if the fillet radius is too large for the edge; check and adjust if necessary
max_possible_fillet = min(tag_height/2, tag_width/2, tag_length/2) - 1e-6
safe_fillet_radius = min(fillet_radius, max_possible_fillet)

result = (
    result.faces('>Z').edges("|Y")
    .fillet(safe_fillet_radius)
)

# Position for the cutout:
# Centered just below the top edges, with a left offset
cutout_center_x = -tag_length / 2 + left_offset + cutout_diameter / 2
cutout_center_y = 0  # center along Y axis on the face

result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(cutout_center_x, cutout_center_y)
    .hole(cutout_diameter)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
