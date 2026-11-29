from cadquery import cq

cq = cq
# Create a cylinder with a diameter of1.27949 units
result = cq.Workplane("XY").circle(1.27949 / 2).extrude(1)
# Create an empty rectangle in the center of the cylinder with a length of 0.787604 units and a width of 0.506095 units
result = result.faces("<Z").workplane().rect(0.787604 / 2,0.506095 / 2, centered=True).cutThruAll()
result.val().exportStl("CoT_RS.stl")