import cadquery as cq

# Sketch a rectangle centered at the origin in the XY plane
length = 0.66788
width = 0.75
height = 0.32847

result = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(length, width, centered=True)
    .extrude(height, both=False)
)

# Ensure the solid remains centered (already centered by construction)

# Export to STL
result.val().exportStl("MCTS.stl")