import cadquery as cq

# Main rectangle dimensions
main_length = 1.5
main_width = 0.413793
main_height = 0.031034

# Cutout rectangle dimensions
cutout_length = (main_length - 1.28276)/2  # = 0.10862
cutout_width = main_width - 0.31034        # = 0.103453
fillet_radius = 0.025

# Extrude main plate
plate = cq.Workplane('XY').rect(main_length, main_width).extrude(main_height)

# Position cutouts symmetrically on X axis, aligned with the long edges
dx = (main_length/2) - (cutout_length/2)
# On Y axis, align with one long edge: so offset in Y is (main_width/2) - (cutout_width/2)
dy = (main_width/2) - (cutout_width/2)

# Function to make a rounded rectangle for cutout, with fillets on two corners along the long edge
def rounded_rect_sketch(wp):
    # Draw rectangle with center at (0,0) (mode replaced with default, since 'center' unsupported)
    s = (
        cq.Sketch()
        .rect(cutout_length, cutout_width)  # Remove mode argument
    )
    # Fillet the two corners at (L/2, -W/2) and (L/2, +W/2)
    s = s.vertices().filter(lambda v: abs(v.X - cutout_length/2) < 1e-6).fillet(fillet_radius)
    return wp.placeSketch(s)

# Left cutout
cutout1 = (
    plate.faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .transformed(offset=(-dx, 0, 0))
)
cutout1 = rounded_rect_sketch(cutout1)

# Right cutout
cutout2 = (
    plate.faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .transformed(offset=(dx, 0, 0))
)
cutout2 = rounded_rect_sketch(cutout2)

# Cut both cutouts
result = (
    plate
    .cut(cutout1.extrude(-main_height))
    .cut(cutout2.extrude(-main_height))
)

# Export
result.val().exportStl("CoT.stl")
