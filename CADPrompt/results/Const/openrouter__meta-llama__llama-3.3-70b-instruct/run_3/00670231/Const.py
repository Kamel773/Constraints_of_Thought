from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 0.9
width = 1.5
height = 0.75
rectangle = cq.Workplane("XY").rect(length, width)

# Step 2: Extrude the rectangular base plate to create a 3D object.
extruded_rectangle = rectangle.extrude(height)

# Step 3: Define the circular hole's dimensions and position.
hole_diameter = 0.45
offset = -0.075
hole_radius = hole_diameter / 2

# Step 4: Position the circular hole in the middle of the rectangle, offset towards the left.
hole_center_x = (width / 2) + offset
hole_center_y = height / 2
hole = cq.Workplane("XY").moveTo(hole_center_x, hole_center_y).circle(hole_radius).extrude(height)

# Step 5: Subtract the circular hole from the extruded rectangle to create the final object.
result = extruded_rectangle.cut(hole)

# Export the result as an STL file
result.val().exportStl("Const.stl")