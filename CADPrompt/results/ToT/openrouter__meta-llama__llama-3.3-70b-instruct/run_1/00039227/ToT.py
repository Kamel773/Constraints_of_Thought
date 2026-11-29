from cadquery import cq

cq = cq.CQ()
# Create a cylinder with a diameter of 1.27949 units
result = cq.cylinder(0.639745, 10)
# Create an empty rectangle in the center of the cylinder with a length of 0.787604 units and a width of 0.506095 units
result = result.faces("<Z").rect(0.787604/2, 0.506095/2, centered=True).cutThruAll()
# Save the output with .val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")