from cadquery import cq

cq = cq
# Sketch two circles
result = (cq.Workplane("XY")
           .circle(0.485133 / 2).circle(0.157385 / 2)
           # Position the smaller circle to the right of the larger circle
           .translate((0.993343 - (0.485133 / 2 + 0.157385 / 2), 0))
           # Connect the circles with two tangent lines
           .add(cq.Workplane("XY").moveTo(0.485133 / 2, 0).lineTo(0.993343 - (0.485133 / 2), 0.157385 / 2).lineTo(0.993343 - (0.485133 / 2) + 0.157385 / 2, 0).close())
           # Extrude the shape
           .extrude(0.243343)
           )

# Save the result as an STL file
result.val().exportStl("ToT.stl")