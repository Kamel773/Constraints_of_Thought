from cadquery import cq

# Create a new CadQuery assembly
assembly = cq.Assembly()

# Sketch a rectangle with semi-circular ends
plate = (cq.Workplane("XY")
           .rect(1.49973, 0.16071)
           .fillet(0.080357/2)
           .extrude(0.05357)
            )

# Create two holes near the center of the semi-circular ends
hole1 = (cq.Workplane("XY")
         .moveTo(0.7, 0)
         .circle(0.0401785).extrude(0.05357)
          )
hole2 = (cq.Workplane("XY")
         .moveTo(0.7, 0.16071)
         .circle(0.0401785).extrude(0.05357)
          )

# Subtract the holes from the plate
result = plate.cut(hole1).cut(hole2)

# Save the result as an STL file
result.val().exportStl("CoT.stl")