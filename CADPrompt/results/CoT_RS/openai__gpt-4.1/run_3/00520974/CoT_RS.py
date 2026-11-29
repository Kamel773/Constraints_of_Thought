import cadquery as cq

# Step 1: Create a 2D square (0.25 x 0.25 units)
square = cq.Workplane("XY").rect(0.25, 0.25)

# Step 2: Extrude the square to a length of 0.5 units (along Z)
cube = square.extrude(0.5)

# Step 3: Export as STL
cube.val().exportStl("CoT_RS.stl")