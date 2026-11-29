import cadquery as cq

# Parameters
o_d = 0.23077  # outer dimension
pad = 0.023077 # wall thickness / padding
i_d = o_d - 2*pad # inner dimension
extrude_len = 0.75

# Create the outer square tube (pipe) in XZ, extruded along Y
pipe = (
    cq.Workplane("XZ")
    .rect(o_d, o_d)
    .extrude(extrude_len, both=False)
)

# Create the inner square (hole), same center, extruded negatively along Y
pipe = (
    pipe.faces("<Y")
    .workplane(centerOption='CenterOfMass')
    .rect(i_d, i_d)
    .extrude(-extrude_len, both=False)
)

# Export the result as STL
pipe.val().exportStl("CoT_RS.stl")
