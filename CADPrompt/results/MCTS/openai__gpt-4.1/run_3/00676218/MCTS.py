import cadquery as cq

# Dimensions
base_size = 1.5
margin = 0.05625
height = 0.023438
top_size = base_size - 2 * margin  # 1.3875

# Create the base square and extrude
result = (
    cq.Workplane("XY")
    .rect(base_size, base_size)
    .extrude(height)
)

# Create the smaller, centered square on top
result = (
    result
    .faces("+Z").workplane(centerOption="CenterOfMass")
    .rect(top_size, top_size)
    .extrude(height)
)

# Export as STL
result.val().exportStl("MCTS.stl")