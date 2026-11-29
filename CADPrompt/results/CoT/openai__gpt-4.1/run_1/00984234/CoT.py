import cadquery as cq

# Main rectangle dimensions
length = 0.982759
width = 0.124138
cut_length = 0.444828
height = 0.827586
height_offset = 0.077586

# Create the main solid
solid = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    # Cut bottom left notch
    .faces("<Z")
    .workplane(centerOption='CenterOfMass')
    .transformed(offset=(-length/2 + cut_length/2, -width/2 + width/2, 0))
    .rect(cut_length, width)
    .cutBlind(height)
    # Cut bottom right notch
    .faces("<Z")
    .workplane(centerOption='CenterOfMass')
    .transformed(offset=(length/2 - cut_length/2, -width/2 + width/2, 0))
    .rect(cut_length, width)
    .cutBlind(height)
)

# Center the object with respect to its width and adjust height
final = solid.translate((0, 0, height/2 + height_offset))

# Export as STL
final.val().exportStl("CoT.stl")
