import cadquery as cq

# Main rectangle dimensions
main_length = 1.5
main_width = 0.413793
main_height = 0.031034

# Cutout rectangle dimensions
cutout_length = (main_length - 1.28276) / 2
cutout_width = main_width - 0.31034
fillet_radius = 0.025

# Calculate y position for cutouts (centered in width)
cutout_y = 0  # Centered along Y
# Calculate x positions for cutouts (at both ends)
cutout_offset_x = (main_length / 2) - (cutout_length / 2)

# Start with the main rectangle (plate)
result = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

def make_cutout():
    # Create the cutout rectangle
    cut = (
        cq.Workplane("XY")
        .rect(cutout_length, cutout_width)
        .extrude(main_height * 2)  # Extrude more than the plate height
    )
    # Fillet the two corners on the long edge (let's say the 'top' edge)
    # To select: After extrusion, select the two top corners
    # To do this, first move to proper location so that (0,0) is rectangle center
    # We'll fillet the top left and top right edges (Z positive, Y positive)
    cut = (
        cut
        .edges('|Y and >Z') # vertical edges at top face
        .fillet(fillet_radius)
    )
    return cut

# Positioning: cutouts are at both ends along X, centered along Y
# Place the cutout at +X
cutout1 = (
    make_cutout()
    .translate((cutout_offset_x, cutout_y, main_height/2))
)
# Place the cutout at -X
cutout2 = (
    make_cutout()
    .translate((-cutout_offset_x, cutout_y, main_height/2))
)

# Cut both from the main plate
result = (
    result
    .cut(cutout1)
    .cut(cutout2)
)

# Export to STL
result.val().exportStl("ToT.stl")