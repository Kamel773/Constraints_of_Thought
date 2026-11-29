from cadquery import cq

# Create a long and thin cylinder with specified dimensions

cylinder = cq.Workplane("XY").circle(0.02262 / 2).extrude(0.75)

# Define the dimensions of the circular holes
hole_diameter = 0.015476

# Position the first hole near the top of the cylinder
hole1 = cq.Workplane("XY").circle(hole_diameter / 2).extrude(0.75 - 0.004167)
hole1 = hole1.translate((0, 0, 0.004167))

# Position the second hole near the bottom of the cylinder
hole2 = cq.Workplane("XY").circle(hole_diameter / 2).extrude(0.123228)
hole2 = hole2.translate((0, 0, 0.75 - 0.123228))

# Position the third hole near the bottom of the cylinder, closer to the center
hole3 = cq.Workplane("XY").circle(hole_diameter / 2).extrude(0.06399)
hole3 = hole3.translate((0, 0, 0.75 - 0.06399))

# Create the three circular holes within the cylinder
result = cylinder.cut(hole1).cut(hole2).cut(hole3)

# Rotate and translate the final assembly for proper orientation
result = result.rotate((0, 0, 0), (0, 0, 1), 0).translate((0, 0, 0))

# Save the output as an STL file
result.val().exportStl("Const.stl")