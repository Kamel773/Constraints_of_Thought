from cadquery import cq

# Step 1: Create a rectangular prism with specified dimensions.
length = 1.5
width = 0.52105
height = 0.15789
rectangular_prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2 & 3: Calculate the diameter of the semi-circle and create a semi-circle shape.
diameter = 0.5 * length + 2 * 0.067116
semi_circle_radius = diameter / 2
semi_circle = cq.Workplane("XY").circle(semi_circle_radius).extrude(height)

# Step 4: Position the semi-circle to cut through the center of one of the longer faces.
semi_circle = semi_circle.translate((length / 2, 0, 0))

# Step 5: Extrude the semi-circle through the height of the prism (already done in step 3)

# Step 6: Cut out the semi-circle shape from the rectangular prism.
result = rectangular_prism.cut(semi_circle)

# Export the result as an STL file.
result.val().exportStl("Const.stl")