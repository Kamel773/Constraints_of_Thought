import cadquery as cq

# Dimensions
outer_dim = 0.23077
padding = 0.023077
inner_dim = outer_dim - 2 * padding  # 0.18462
length = 0.75

# Create the outer square tube
pipe = (
    cq.Workplane("XZ")
    .rect(outer_dim, outer_dim)
    .extrude(length)
)

# Create the inner square (cutout)
pipe = (
    pipe
    .faces("-Y")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(inner_dim, inner_dim)
    .cutBlind(-length)
)

# Export as STL
pipe.val().exportStl("MCTS.stl")