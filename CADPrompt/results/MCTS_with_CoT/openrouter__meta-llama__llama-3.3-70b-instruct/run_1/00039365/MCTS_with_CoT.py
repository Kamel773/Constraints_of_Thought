import cadquery as cq; import numpy as np; 
# Define the points for the parallelogram
points = [(0.6147, 0), (1.500795, 0), (0.886095, 0.354438), (0, 0.354438)]
# Sketch the parallelogram
parallelogram = cq.Workplane('XY').polyline(points).close().extrude(0.425326)
# Define the dimensions of the square
square_dim_x = 0.306589
square_dim_y = 0.25874
# Calculate the center of the parallelogram
center_x = np.mean([point[0] for point in points])
center_y = np.mean([point[1] for point in points])
# Draw the square inside the parallelogram
square = cq.Workplane('XY').rect(square_dim_x, square_dim_y).center(center_x, center_y).extrude(-0.425326)
# Subtract the square from the parallelogram to create the hole
result = parallelogram.cut(square)
# Export the result as an STL file
result.val().exportStl("MCTS_with_CoT.stl")