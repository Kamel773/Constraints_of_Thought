import cadquery as cq

# Step 1: Create the base square
base = cq.Workplane('XY').box(1.5, 1.5, 0.0255)

# Step 2: Cut the smaller rectangle from the center
result = base.cut(
    cq.Workplane('XY').box(0.12, 0.24, 0.0255)
)

# Step 3: Export as STL
result.val().exportStl('CoT_RS.stl')
