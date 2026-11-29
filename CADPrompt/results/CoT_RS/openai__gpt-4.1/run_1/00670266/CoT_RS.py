import cadquery as cq

# Dimensions
length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
cutout_diameter = 0.195965
cutout_radius = cutout_diameter / 2
cutout_offset_left = 0.228625

# Create base rectangle
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Fillet top two edges (find the top edges, then fillet)
# Get the top face, then select the two top edges (left and right on the +Y side)
result = (
    result
    .edges('|Z and >Y')
    .fillet(fillet_radius)
)

# Add circular cutout, centered just below the top edge, offset from left edge
# Calculate the position:
# The top face center is at (0, width/2, height/2)
# The cutout center X: -length/2 + cutout_offset_left
# The cutout center Y: +width/2 - fillet_radius (place just below fillet)
# The cutout center Z: half the height (on the top face)
cutout_center_x = -length / 2 + cutout_offset_left
cutout_center_y = width / 2 - fillet_radius - cutout_radius * 0.1  # Slightly below the fillet
cutout_center_z = height / 2

result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(cutout_center_x, cutout_center_y - width/2)  # Adjust from face center
    .hole(cutout_diameter)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
