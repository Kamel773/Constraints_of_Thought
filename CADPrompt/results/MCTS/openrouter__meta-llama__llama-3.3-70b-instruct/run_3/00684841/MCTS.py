from cadquery import cq

# Create a sketch of a minor sector of a circle with a radius of 0.18 units on the XZ plane.
result = (cq.Workplane("XZ")
         .moveTo(0, 0).lineTo(0.18, 0).threePointArc((0.18, 0.18), (0, 0.18)).close()
          )

# Extrude the sketch along a path defined by a rectangle with dimensions 0.0075 by 0.750037 units, centered at (-0.00375, 0) on the XY plane.
result = (result.extrude((0.0075, 0.750037), (0, -0.00375))
           )

# Create a sketch of another sector, centered at the same point, but with a marginally smaller radius of 0.18 units, and place it on the original object to prepare for negative extrusion.
inner_sector = (cq.Workplane("XZ")
              .moveTo(0, 0).lineTo(0.179, 0).threePointArc((0.179, 0.179), (0, 0.179)).close()
                )

# Use this second sketch to negatively extrude through the original object to cut out the inside, leaving a small sector from a hollow cylinder.
result = (result.faces("<Z")
         .workplane(-0.375)
         .placeSketch(inner_sector)
         .cutThruAll()
           )

# Adjust the final object's position by translating it to (0.180047, -0.375015, 0) and rotating it 180 degrees around the Z-axis.
result = (result.translate((0.180047, -0.375015, 0))
         .rotate((0, 0, 1), (0, 0, 0), 180)
           )

# Save the output as an STL file
result.val().exportStl("MCTS.stl")