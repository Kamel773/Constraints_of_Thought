from cadquery import Assembly, cq

# Step 1: Create a rectangular prism with specified dimensions.
length = 1.5
width = 0.52105
height = 0.15789
rectangular_prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Calculate the diameter of the semi-circle.
diameter = 0.75 + 2 * 0.067116
radius = diameter / 2

# Step 3 & 4: Position the semi-circle at the center of one of the longer faces of the prism and cut out the semi-circle shape from the rectangular prism.
semi_circle = cq.Workplane("XY").moveTo(length/2 - radius, 0).circle(radius).extrude(height)
result = rectangular_prism.cut(semi_circle)

# Step 5: Ensure the semi-circle is extruded through the height of the prism.
# This step is implicitly handled in step 4.

# Export the result as an STL file.
result.val().exportStl("Const.stl")