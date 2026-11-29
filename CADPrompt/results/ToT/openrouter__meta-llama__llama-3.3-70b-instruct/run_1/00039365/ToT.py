from cadquery import cq

cq = cq
# Define the points for the parallelogram
points = [(0.6147, 0), (1.500795, 0), (0.886095, 0.354438), (0, 0.354438)]
# Sketch the parallelogram and extrude it to a height of 0.425326 units
result = (cq.Workplane("XY")
           .polyline(points)
           .close()
           .extrude(0.425326)
           )
# Draw a square inside the extruded parallelogram with dimensions 0.306589 units by 0.25874 units
square = (cq.Workplane("XY")
            .rect(0.306589, 0.25874)
            .extrude(-0.425326)
            )
# Negatively extrude the square to create a square-shaped hole going through the extruded parallelogram
final_result = result.cut(square.val().translate((0.5*(1.500795-0), 0.5*0.354438, 0)))
# Save the output as an STL file
final_result.val().exportStl("ToT.stl")