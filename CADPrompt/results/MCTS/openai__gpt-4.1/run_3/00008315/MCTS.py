import cadquery as cq

# Step 1: Sketch rectangle on XY plane
length = 0.75
width = 0.0075
height = 0.075

result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 3: Ensure the center is at the origin (CadQuery extrudes symmetrically by default)
# But if required explicitly:
result = result.translate((0, 0, -height/2))

# Export as STL
cq.exporters.export(result, "MCTS.stl")