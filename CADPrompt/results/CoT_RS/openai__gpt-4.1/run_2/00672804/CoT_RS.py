import cadquery as cq

# Step 1: Create a square base
result = (
    cq.Workplane('XY')
    .rect(1.5, 1.5)
    .extrude(0.1125)
)

# Step 2: Cut a small center hole
diameter = 0.15
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .hole(diameter)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
