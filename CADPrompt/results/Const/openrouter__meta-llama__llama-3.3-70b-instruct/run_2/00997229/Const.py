from cadquery import cq

# Define the parameters
length = 0.848067
width = 0.197368
circle1_diameter = 0.157782
circle2_diameter = 0.196626
extrude_height = 1.0
hole1_diameter = 0.094737
hole2_diameter = 0.094737

# Create a sketch of a long rectangle for the wrench body
rect = cq.Workplane("XY").rect(length, width)

# Replace the ends of the rectangle with two circles
circle1 = cq.Workplane("XY").circle(circle1_diameter / 2).extrude(extrude_height)
circle2 = cq.Workplane("XY").translate((length, 0)).circle(circle2_diameter / 2).extrude(extrude_height)

# Create two circular holes within the two circular ends of the wrench
hole1 = cq.Workplane("XY").circle(hole1_diameter / 2).extrude(extrude_height)
hole2 = cq.Workplane("XY").translate((length, 0)).circle(hole2_diameter / 2).extrude(extrude_height)

# Combine the shapes
wrench = circle1.union(circle2)

# Cut out the holes
wrench = wrench.cut(hole1)
wrench = wrench.cut(hole2)

# Save the result
result = wrench.val()
result.exportStl("Const.stl")