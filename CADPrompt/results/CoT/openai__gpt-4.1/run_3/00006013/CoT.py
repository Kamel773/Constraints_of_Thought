import cadquery as cq

# Step 1: Create a 2D rectangle with length 0.42 and width 0.75 units
rect = cq.Workplane("XY").rect(0.42, 0.75)

# Step 2: Extrude the rectangle by 0.015 units
solid = rect.extrude(0.015)

# Step 3: Export the result as an STL file
solid.val().exportStl("CoT.stl")