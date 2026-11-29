import cadquery as cq

# Main rectangle dimensions
main_length = 0.982759
main_width = 0.124138
extrude_height = 0.827586
corner_cut_length = 0.444828
corner_cut_width = main_width

# Create the main rectangle sketch
result = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(extrude_height)
)

# Cut out bottom left corner
result = (
    result.faces("<Z")
    .workplane()
    .transformed(offset=(
        -main_length/2 + corner_cut_length/2, 
        -main_width/2 + corner_cut_width/2, 0))
    .rect(corner_cut_length, corner_cut_width)
    .cutBlind(-extrude_height)
)

# Cut out bottom right corner
result = (
    result.faces("<Z")
    .workplane()
    .transformed(offset=(
        main_length/2 - corner_cut_length/2, 
        -main_width/2 + corner_cut_width/2, 0))
    .rect(corner_cut_length, corner_cut_width)
    .cutBlind(-extrude_height)
)

# Center the object in width (already centered in x and y), adjust Z position by 0.077586 units
result = result.translate((0, 0, 0.077586))

# Export STL
result.val().exportStl("ToT.stl")