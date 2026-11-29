from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
rect = cq.Workplane("XY").rect(0.75, 0.4)

# Step 2: Extrude the rectangle to create a 3D object with a specified height.
obj = rect.extrude(0.2375)

# Step 3: Add a circular hole at the center of the rectangle.
hole = cq.Workplane("XY").circle(0.11875 / 2).extrude(0.2375)

# Step 4: Subtract the hole from the rectangular object to create the final shape.
final_obj = obj - hole

# Export the final object as an STL file.
final_obj.val().exportStl("Const.stl")