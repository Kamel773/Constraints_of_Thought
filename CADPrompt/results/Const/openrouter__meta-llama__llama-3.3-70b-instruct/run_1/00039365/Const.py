from cadquery import cq

# Step 1: Sketch a parallelogram with given points
point1 = (0.6147, 0)
point2 = (1.500795, 0)
point3 = (0.886095, 0.354438)
point4 = (0, 0.354438)
parallelogram = cq.Workplane('XY').polyline([point1, point2, point3, point4, point1]).close()

# Step 2: Extrude the parallelogram to a specified height
height = 0.425326
base_shape = parallelogram.extrude(height)

# Step 3: Draw a square with given dimensions inside the extruded parallelogram
square_width = 0.306589
square_height = 0.25874
position = 'centered'
square = cq.Workplane('XY').rect(square_width, square_height).center(0.5 * (point1[0] + point4[0]), 0.5 * (point1[1] + point4[1]))

# Step 4: Negatively extrude the square to create a hole through the parallelogram
hole_depth = 0.425326
hole_alignment = 'centered'
hole_shape = 'square'
result = base_shape.cut(square.extrude(-height))

# Export the result as an STL file
result.val().exportStl('Const.stl')