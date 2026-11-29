import cadquery as cq

length = 0.982759
width = 0.124138
extrude_height = 0.827586
cutout_length = 0.444828
cutout_width = width
z_offset = 0.077586

# Create base plate and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(extrude_height)
)

# Cut bottom left corner
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .transformed(offset=(
        -0.5 * (length - cutout_length),
        -0.5 * width,
        0
    ))
    .rect(cutout_length, cutout_width)
    .cutBlind(0.01)
)

# Cut bottom right corner
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .transformed(offset=(
        0.5 * (length - cutout_length),
        -0.5 * width,
        0
    ))
    .rect(cutout_length, cutout_width)
    .cutBlind(0.01)
)

# Translate the final part
result = result.translate((0, 0, z_offset))

result.val().exportStl("MCTS_with_CoT.stl")