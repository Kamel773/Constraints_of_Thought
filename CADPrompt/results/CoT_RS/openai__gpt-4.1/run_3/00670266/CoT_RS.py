import cadquery as cq

# Tag dimensions
length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
cutout_diameter = 0.195965
cutout_radius = cutout_diameter / 2
cutout_offset_from_left = 0.228625

# Create the base rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Apply fillet to the top edges (front face, left and right edges)
# Top edges are those along the Y axis at the max Z face
result = (
    result.edges('|Z and (>Y or <Y)')
    .fillet(fillet_radius)
)

# Calculate the position for the circular cutout
# The center is offset from the left edge, and vertically centered just below the top edge
cutout_center_x = -length/2 + cutout_offset_from_left
cutout_center_y = 0  # Centered along width
cutout_center_z = height / 2  # Start from the top face

# Make the circular cutout
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .moveTo(cutout_center_x, cutout_center_y)
    .hole(cutout_diameter)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
