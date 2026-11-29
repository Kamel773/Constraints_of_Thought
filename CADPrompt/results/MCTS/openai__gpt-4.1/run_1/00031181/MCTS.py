import cadquery as cq

# Dimensions in meters
length = 0.61135
width = 0.36026
height = 0.33843

# 1. Sketch a rectangle centered at the origin
result = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(length, width)
    # 2. Extrude symmetrically by height to form the prism
    .extrude(height, both=True)
    # 3. The extrusion is already centered at the origin
)

# Export as STL
result.val().exportStl("MCTS.stl")