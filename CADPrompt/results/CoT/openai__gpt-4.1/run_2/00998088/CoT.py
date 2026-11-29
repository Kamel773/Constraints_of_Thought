import cadquery as cq

# Main rectangle dimensions
length = 1.5
width = 0.413793
height = 0.031034

# Cutout rectangle dimensions
cutout_length = (length - 1.28276) / 2  # = 0.10862
cutout_width = width - 0.31034         # = 0.103453
fillet_radius = 0.025

# Create the main rectangular plate
plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Positions for cutouts (centered along Y, symmetric along X)
cutout_offset_x = (length / 2) - (cutout_length / 2)  # distance from center to cutout center on X
cutout_center_y = 0  # centered along Y

# Function to create a rectangle with two filleted corners (on the longer edge)
def cutout_sketch():
    # Start at bottom-left of the rectangle
    p = (
        cq.Sketch()
        .rect(cutout_length, cutout_width)
        # Fillet bottom-left (0,0) and bottom-right (cutout_length,0) corners
        .vertices("<Y")  # vertices with minimum Y (bottom)
        .fillet(fillet_radius)
    )
    return p

# Add first cutout (left side)
plate = (
    plate.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(-cutout_offset_x, cutout_center_y)
    .placeSketch(cutout_sketch())
    .cutBlind(-height)
)

# Add second cutout (right side)
plate = (
    plate.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(cutout_offset_x, cutout_center_y)
    .placeSketch(cutout_sketch())
    .cutBlind(-height)
)

# Export the result as STL
plate.val().exportStl("CoT.stl")
