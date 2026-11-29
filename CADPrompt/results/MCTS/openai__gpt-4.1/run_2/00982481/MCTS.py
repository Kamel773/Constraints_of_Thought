import cadquery as cq

# Step 1: Sketch base circle on XY plane
diameter_base = 0.681818
height_base = 0.681818

diameter_top = 1.5
height_top = 0.252273

# Create the base cylinder
result = (
    cq.Workplane('XY')
    .circle(diameter_base/2)
    .extrude(height_base)
)

# Sketch a larger circle on the top face and extrude it upward
result = (
    result
    .faces('>Z')
    .workplane()
    .circle(diameter_top/2)
    .extrude(height_top)
)

# Export to STL
result.val().exportStl("MCTS.stl")