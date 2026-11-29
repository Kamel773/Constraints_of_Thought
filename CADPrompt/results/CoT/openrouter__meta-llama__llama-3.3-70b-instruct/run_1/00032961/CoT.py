from cadquery import cq

# Create a sketch of the rectangle with semi-circular ends
plate = (cq.Sketch()
           .rect(1.49973, 0.16071)
           .vertices()
           .fillet(0.080357/2)
            )

# Extrude the sketch by 0.05357 units
plate = plate.extrude(0.05357)

# Create two holes with a diameter of 0.08357 units near the center of one of the semi-circular ends
hole1 = cq.Workplane('XY').circle(0.080357/2).extrude(0.05357)
hole2 = cq.Workplane('XY').circle(0.080357/2).extrude(0.05357)
plate = plate.cut(hole1.val().translate((0.2, 0.080355, 0)))
plate = plate.cut(hole2.val().translate((1.29973, 0.080355, 0)))

# Save the output as an STL file
plate.val().exportStl("CoT.stl")