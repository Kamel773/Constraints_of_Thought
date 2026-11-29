import cadquery as cq; import numpy as np; 
# Define the points for the parallelogram
points = [(0.6147, 0), (1.500795, 0), (0.886095, 0.354438), (0, 0.354438)]
# Create a new workplane and sketch the parallelogram
wp = cq.Workplane('XY').polyline(points).close()
# Extrude the parallelogram to a height of 0.425326 units
extruded_parallelogram = wp.extrude(0.425326)
# Draw a square inside the extruded parallelogram with dimensions 0.306589 units by 0.25874 units
square = cq.Workplane('XY').rect(0.306589, 0.25874)
# Position the square at the center of the parallelogram
center_x = np.mean([p[0] for p in points])
center_y = np.mean([p[1] for p in points])
square = square.translate((center_x - 0.306589/2, center_y - 0.25874/2, 0))
# Negatively extrude the square to create a square-shaped hole through the extruded parallelogram
result = extruded_parallelogram.cut(square.extrude(-0.425326))
# Export the final solid using .val().exportStl()
result.val().exportStl("MCTS_with_CoT.stl")