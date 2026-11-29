import cadquery as cq

# Dimensions
outer_side = 0.23077
padding = 0.023077
inner_side = outer_side - 2 * padding  # 0.18462
length = 0.75

# Create the outer square pipe
result = (
    cq.Workplane("XZ")
    .rect(outer_side, outer_side)
    .extrude(length, both=False, combine=True)
)

# Cut the inner hole
result = (
    result.faces("<Y").workplane(centerOption="CenterOfMass")
    .rect(inner_side, inner_side)
    .cutBlind(-length)
)

# Export to STL
result.val().exportStl("MCTS.stl")