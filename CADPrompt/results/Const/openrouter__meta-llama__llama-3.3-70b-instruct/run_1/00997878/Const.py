from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 0.448905
width = 0.75
height = 0.375
base_plate = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2 & 3: Define the dimensions and position of the rectangular holes.
hole1_length = 0.328467
hole1_width = 0.229927
hole1_x = -0.0520075
hole1_y = 0
hole2_length = 0.328467
hole2_width = 0.229927
hole2_x = 0.0520075
hole2_y = 0
hole1 = (cq.Workplane("XY").rect(hole1_length, hole1_width).translate((hole1_x, hole1_y))).extrude(height)
hole2 = (cq.Workplane("XY").rect(hole2_length, hole2_width).translate((hole2_x, hole2_y))).extrude(height)

# Step 4: Specify the space between the two holes to maintain symmetry.
# This is already considered in the calculation of hole1_x and hole2_x

# Step 5: Cut the holes from the base plate and then extrude the result to form the 3D cinder block-like object with specified depth.
depth = 0.136861
rounded_corners = True
object = base_plate.cut(hole1).cut(hole2)

# Step 6: Combine all geometric elements to form the final object.
# This is already done in the previous step.

# Export the object as an STL file.
object.val().exportStl("Const.stl")