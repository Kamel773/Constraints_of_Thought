import cadquery as cq

# Main rectangle dimensions
length = 0.982759
width = 0.124138
height = 0.827586

# Cutout rectangle dimensions
cutout_length = 0.444828
cutout_width = width

# Create main solid
main = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Bottom left cutout
cutout_bl = (
    cq.Workplane("XY")
    .rect(cutout_length, cutout_width)
    .extrude(height)
    .translate((-(length/2) + cutout_length/2, -(width/2) + cutout_width/2, 0))
)

# Bottom right cutout
cutout_br = (
    cq.Workplane("XY")
    .rect(cutout_length, cutout_width)
    .extrude(height)
    .translate(((length/2) - cutout_length/2, -(width/2) + cutout_width/2, 0))
)

# Subtract the cutouts
final = main.cut(cutout_bl).cut(cutout_br)

# Translate to center in Z (if needed)
final = final.translate((0, 0, 0.077586))

# Export as STL
final.val().exportStl("CoT_RS.stl")
