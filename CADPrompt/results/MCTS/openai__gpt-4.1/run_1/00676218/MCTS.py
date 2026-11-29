import cadquery as cq

# Dimensions
base_size = 1.5      # Side length of bottom square
margin = 0.05625     # Margin on each side for the top square
height = 0.023438    # Extrusion height for both squares
top_size = base_size - 2 * margin  # Side length of top square (1.5 - 2*0.05625 = 1.3875)

# Create the base square and extrude
result = (
    cq.Workplane("XY")
    .rect(base_size, base_size)
    .extrude(height)
)

# Create the top, smaller square and extrude it on top of the base
result = (
    result
    .faces("+Z").workplane(centerOption="CenterOfBoundBox")
    .rect(top_size, top_size)
    .extrude(height)
)

# Export as STL
result.val().exportStl("MCTS.stl")