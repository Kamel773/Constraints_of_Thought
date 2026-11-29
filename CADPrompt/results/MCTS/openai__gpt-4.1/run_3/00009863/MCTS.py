import cadquery as cq

# Parameters
total_length = 1.5
width = 0.83721
height = 0.07849

# 1. Sketch rectangle centered on XY plane
# 2. Extrude upward to form prism
prism = (
    cq.Workplane("XY")
    .rect(total_length, width, centered=True)
    .extrude(height)
)

# 3. Ensure the base is centered at the origin in the XY plane
# Since extrusion is upward from the XY plane, the base is already at z=0
# and the center in XY is at (0,0). So no move is necessary.

# Export the result
prism.val().exportStl("MCTS.stl")