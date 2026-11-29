from cadquery import cq

cq = cq
# Create a square with a length and width of 0.830095 units and extrude it to a height of 0.1703531 units
result = (cq.Workplane("XY").rect(0.830095, 0.830095).extrude(0.1703531))
# Hollow out the inside of the shape by cutting a smaller square from it
result = result.faces("<Z").workplane().rect(0.676879, 0.676879).cutBlind(-0.105467)
# Create a small circle with a diameter of 0.327945 units that is extruded to a height slightly less than the square
circle = (cq.Workplane("XY").circle(0.327945 / 2).extrude(0.105467))
# Position the circle at the bottom of the square
result = result.union(circle)
# Create four smaller circles each with a diameter of 0.25606 units and a height of 0.094448 units
small_circle = (cq.Workplane("XY").circle(0.25606 / 2).extrude(0.094448))
# Position the circles on top of the square
result = result.union(small_circle.translate((0.275, 0.275, 0.076)))
result = result.union(small_circle.translate((0.275, -0.275, 0.076)))
result = result.union(small_circle.translate((-0.275, 0.275, 0.076)))
result = result.union(small_circle.translate((-0.275, -0.275, 0.076)))
# Save the output with.val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")