import cadquery as cq

# Parameters
total_length = 0.982759
width = 0.124138
cut_length = 0.444828
extrude_height = 0.827586
height_adjust = 0.077586

# Create 2D profile on XY plane
profile = (
    cq.Workplane("XY")
    .rect(total_length, width)
)

# Cut two slots from the extruded solid
solid = profile.extrude(extrude_height)

# Define the first cut (left slot)
cut1 = (
    cq.Workplane("XY")
    .rect(cut_length, width)
    .translate((-(total_length - cut_length)/2, 0, extrude_height/2))
    .extrude(extrude_height, both=True)
)

# Define the second cut (right slot)
cut2 = (
    cq.Workplane("XY")
    .rect(cut_length, width)
    .translate(((total_length - cut_length)/2, 0, extrude_height/2))
    .extrude(extrude_height, both=True)
)

# Cut the slots from the main solid
solid = solid.cut(cut1).cut(cut2)

# Move the object up by height_adjust
solid = solid.translate((0, 0, height_adjust))

# Export as STL
solid.val().exportStl("CoT.stl")
