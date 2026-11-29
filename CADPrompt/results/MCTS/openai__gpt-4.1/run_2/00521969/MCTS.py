import cadquery as cq

# Parameters
length = 0.74999
width = 0.73843
height = 0.11078
corner_radius = 0.038

# 1. Sketch a rectangle on the XY plane
data = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    # 2. Apply fillets to all four corners
    .faces('>Z').edges().fillet(corner_radius)
)

# Export as STL
data.val().exportStl("MCTS.stl")