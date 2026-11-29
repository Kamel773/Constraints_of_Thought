import cadquery as cq

# Step 1: Create the main square
main_square = cq.Workplane("XY").box(1.5, 1.5, 0.0255, centered=(True, True, False))

# Step 2: Create the inner rectangle (cutout)
inner_cutout = cq.Workplane("XY").box(0.12, 0.24, 0.0255, centered=(True, True, False))

# Step 3: Subtract the inner rectangle from the main square
result = main_square.cut(inner_cutout)

# Step 4: Export the result as STL
result.val().exportStl("CoT_RS.stl")