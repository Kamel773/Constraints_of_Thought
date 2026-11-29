import cadquery as cq

# Step 1: Create a 2D rectangle with length 0.42 and width 0.75
result = (
    cq.Workplane('XY')
    .rect(0.75, 0.42)
    .extrude(0.015)
)

# Step 2: Export as STL
result.val().exportStl("CoT_RS.stl")