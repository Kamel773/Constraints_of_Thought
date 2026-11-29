from cadquery import cq

# Define the dimensions of the rectangular prism
length = 1.5
width = 1.2
height = 0.15

# Define the diameter of the large circular hole
hole_diameter = 0.675

# Define the diameter of the smaller circular holes
small_hole_diameter = 0.1968

# Define the spacing from the edges of the rectangle
spacing = 0.033

# Create a rectangular base plate with the specified dimensions
result = cq.Workplane("XY").rect(length, width).extrude(height)

# Position the center of the large circular hole at the center of the rectangle
hole_center = (0, 0)

# Extrude the large circular hole through the rectangle
result = result.faces("<Z").workplane().hole(hole_diameter / 2)

# Position the smaller circular holes on the left and right sides of the large hole
small_hole1_center_x = -0.5* (width - 2 * spacing - hole_diameter)
small_hole2_center_x = 0.5* (width - 2 * spacing - hole_diameter)

# Extrude the smaller circular holes through the rectangle
result = result.faces("<Z").workplane().move(small_hole1_center_x, 0).hole(small_hole_diameter /2)
result = result.faces("<Z").workplane().move(small_hole2_center_x, 0).hole(small_hole_diameter /2)

# Save the result as an STL file
result.val().exportStl("Const.stl")