import cadquery as cq

# Step 1: Create a 2D rectangle to define the base profile
length = 0.42
width = 0.75
rect_profile = cq.Workplane("XY").rect(width, length)

# Step 2: Extrude the rectangle to create a 3D solid with the required thickness
extrude_distance = 0.015
solid = rect_profile.extrude(extrude_distance)

# Export the result as STL
solid.val().exportStl("Const.stl")