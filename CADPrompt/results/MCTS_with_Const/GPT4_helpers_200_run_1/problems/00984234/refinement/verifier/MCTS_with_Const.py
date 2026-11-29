import cadquery as cq
length = 0.982759
width = 0.124138
extrude_height = 0.827586
cut_length = 0.444828
cut_width = width
# Create the main rectangle sketch
profile = (
    cq.Workplane("XY")
    .moveTo(-length/2, -width/2)
    .lineTo(length/2, -width/2)
    .lineTo(length/2, width/2)
    .lineTo(-length/2, width/2)
    .close()
    # Cut left bottom rectangle
    .moveTo(-length/2, -width/2)
    .rect(cut_length, cut_width, centered=False)
    # Cut right bottom rectangle
    .moveTo(length/2 - cut_length, -width/2)
    .rect(cut_length, cut_width, centered=False)
    # Extrude with cutouts
    .extrude(extrude_height)
)
# Translate to center in width (Y axis) and adjust height (Z) by 0.077586
result = profile.translate((0, 0, 0.077586))
result.val().exportStl("MCTS_with_Const.stl")
