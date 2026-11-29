import cadquery as cq

# Step 1: Create a long rectangular prism with given dimensions (length=0.3, width=0.7, height=0.3)
# CadQuery boxes are defined as (length in X, width in Y, height in Z)
result = cq.Workplane("XY").box(0.3, 0.7, 0.3)

# Step 2: Export the result as STL
result.val().exportStl("CoT_RS.stl")