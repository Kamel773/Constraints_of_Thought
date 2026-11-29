from cadquery import cq

cq = cq
# Create a cylinder with a diameter of 1.27949 units
result = (cq.Workplane("XY")
           .circle(1.27949 / 2)
           .extrude(1)
           # Create an empty rectangle in the center of the cylinder
           # with a length of 0.787604 units and a width of 0.506095 units
           # To create an empty rectangle, we subtract a smaller rectangle
           # from a larger rectangle that fits the cylinder's diameter
           )
result = (cq.Workplane("XY")
           .circle(1.27949 / 2)
           .extrude(1)
           .faces("<Z")
           .rect(0.787604, 0.506095, forConstruction=True)
           # The push method does not exist in CadQuery, use the workplane
           # to create the hole in the center
           .workplane(offset=0.5)
           .rect(0.1, 0.1)
           .cutThruAll())
# Save the output with .val().exportStl("CoT.stl")
result.val().exportStl("CoT.stl")