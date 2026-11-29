import cadquery as cq
from cadquery import cq
# Define the points of the parallelogram
points = [(0.6147, 0), (1.500795, 0), (0.886095, 0.354438), (0, 0.354438)]
# Create a new CAD part by sketching a parallelogram and then extruding it to a height of 0.425326 units
result = (cq.Workplane("XY")
          .polyline(points)
          .close()
          .extrude(0.425326))
# Draw a square inside the extruded parallelogram with dimensions 0.306589 units by 0.25874 units
square = (cq.Workplane("XY")
           .rect(0.306589, 0.25874)
           .extrude(-0.425326))
# Negatively extrude the square to create a square-shaped hole through the entire height of the parallelogram,
# aligning the square centrally within the parallelogram
result = result.cut(square.translate((0.5 * (1.500795 - 0.6147), 0.5 * 0.354438)))
# Export the final solid using.val().exportStl("MCTS_with_Const.stl")
result.val().exportStl("MCTS_with_Const.stl")