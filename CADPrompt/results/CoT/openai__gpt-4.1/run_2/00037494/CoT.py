import cadquery as cq

# Parameters
town = 0.23077
inner_pad = 0.023077
inner_dim = town - 2 * inner_pad
length = 0.75

# Create outer square profile
outer = (
    cq.Workplane('XZ')
    .rect(town, town)
    .extrude(length, both=False)
)

# Create inner square (hole)
inner = (
    cq.Workplane('XZ')
    .rect(inner_dim, inner_dim)
    .extrude(-length, both=False)
)

# Subtract inner from outer to make pipe
pipe = outer.cut(inner)

# Export to STL
pipe.val().exportStl("CoT.stl")
