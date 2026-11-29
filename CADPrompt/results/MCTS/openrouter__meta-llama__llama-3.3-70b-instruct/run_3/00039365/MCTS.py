from cadquery import cq

# Step 1: Sketch a parallelogram defined by the given points on the X-Y plane
result = (cq.Workplane("XY")
              .polyline([(0.6147, 0), (1.500795, 0), (0.886095, 0.354438), (0, 0.354438)])
              .close()
              )

# Step 2: Extrude the parallelogram sketch to a height of 0.425326 units
result = result.extrude(0.425326)

# Step 3: Draw a square inside the extruded parallelogram with dimensions 0.306589 units by 0.25874 units,
#         aligning it centrally within the parallelogram.
# First, we need to find the center of the parallelogram
# For simplicity, let's assume the center is roughly the average of the x and y coordinates of the parallelogram's vertices
center_x = (0.6147 + 1.500795 + 0.886095 + 0) / 4
center_y = (0 + 0 + 0.354438 + 0.354438) / 4

square = (cq.Workplane("XY")
           .rect(0.306589, 0.25874)
           .translate((center_x - 0.306589/2, center_y - 0.25874/2))
           )

# Step 4: Negatively extrude the centrally aligned square through the entire height of the extruded parallelogram
result = result.cut(square.extrude(-0.425326))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")