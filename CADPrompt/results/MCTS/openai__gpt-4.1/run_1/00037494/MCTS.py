import cadquery as cq

# Dimensions
outer_len = 0.23077
inner_padding = 0.023077
inner_len = outer_len - 2*inner_padding  # 0.18462
extrude_len = 0.75

# Create the outer square pipe solid (X-Z plane, extruded along Y)
pipe = (
    cq.Workplane("XZ")
    .rect(outer_len, outer_len)
    .extrude(extrude_len, both=False)
)

# Create the inner cut (smaller square, centered, extruded negatively along Y)
pipe = (
    pipe.faces("<Y")
    .workplane(centerOption="CenterOfMass")
    .rect(inner_len, inner_len)
    .cutBlind(-extrude_len)
)

# Export as STL
pipe.val().exportStl("MCTS.stl")