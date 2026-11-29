import cadquery as cq

# Main rectangle dimensions
length = 1.5
width = 0.413793
height = 0.031034

# Cutout rectangle dimensions
cutout_length = (length - 1.28276) / 2  # along X
cutout_width = width - 0.31034          # along Y
fillet_radius = 0.025

# Create main plate
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Positions for cutouts (symmetrical, aligned with ends)
x_offset = (length / 2) - (cutout_length / 2)
y_offset = 0  # Centered along Y

# Cut the two rounded rectangles from the plate
for sign in [-1, 1]:
    x_pos = sign * x_offset
    # The workplane must be created on the face for correct placement
    # Fillet all corners of cutout rectangle (all 4 vertices)
    result = (
        result
        .faces('>Z')
        .workplane(centerOption='CenterOfMass')
        .center(x_pos, y_offset)
        .rect(cutout_length, cutout_width)
        .vertices()
        .fillet(fillet_radius)
        .cutBlind(-height)
    )

# Export result
result.val().exportStl("CoT_RS.stl")
