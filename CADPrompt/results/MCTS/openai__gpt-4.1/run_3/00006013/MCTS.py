import cadquery as cq

# Sketch a rectangle with length 0.42 and width 0.75 on the XY plane
result = (
    cq.Workplane('XY')
    .rect(0.42, 0.75, centered=True)
    .extrude(0.015)
)

# Ensure the solid is oriented with its base on the XY plane (already the case with default settings)

# Export to STL
result.val().exportStl("MCTS.stl")