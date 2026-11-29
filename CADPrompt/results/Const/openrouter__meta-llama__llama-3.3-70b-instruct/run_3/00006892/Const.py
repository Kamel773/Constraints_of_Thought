from cadquery import cq

# Step 1: Create a rectangular prism with specified dimensions.
length = 1.5
width = 0.52105
height = 0.15789
prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Calculate the diameter of the semi-circle.
diameter = 0.5 * length + 2 * 0.067116

# Step 3: Calculate the radius of the semi-circle.
radius = diameter / 2

# Step 4: Position the semi-circle at the center of one of the longer faces of the prism.
semi_circle = cq.Workplane("XY").moveTo(length/2, 0).circle(radius).extrude(height)

# Step 5: Extrude the semi-circle through the height of the prism and subtract it from the prism.
result = prism.cut(semi_circle)

# Export the result as an STL file.
result.val().exportStl("Const.stl")