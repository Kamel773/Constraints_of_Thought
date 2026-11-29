from cadquery import cq

cq_wp = cq.Workplane("XY")
# Create a cylinder with a diameter of 1.27949 units
result = cq_wp.cylinder(1.27949/2, 10)
# Create an empty rectangle in the center of the cylinder with a length of 0.787604 units and a width of 0.506095 units
rectangle = cq_wp.rect(0.787604/2, 0.506095/2).extrude(-10)
# Subtract the rectangle from the cylinder
result = result.cut(rectangle)
# Save the output with .val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")