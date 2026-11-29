from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 0.9
width = 1.5
height = 0.75
rectangle = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Extrude the rectangular base plate to create a 3D solid.
# Already done in step 1

# Step 3: Define the circular hole's dimensions and position.
hole_diameter = 0.45
hole_offset = -0.075
hole_radius = hole_diameter / 2

# Step 4: Create the circular hole in the middle of the rectangle, offset towards the left.
hole = cq.Workplane("XY").circle(hole_radius).extrude(height)
hole = hole.translate((hole_offset, 0, 0))

# Step 5: Perform a Boolean subtraction to remove the hole from the rectangular solid.
result = rectangle.cut(hole)

# Export the result as an STL file
result.val().exportStl("Const.stl")