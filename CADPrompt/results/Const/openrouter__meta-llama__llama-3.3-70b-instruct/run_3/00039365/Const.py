from cadquery import cq

# Define the points of the parallelogram
point1 = (0.6147, 0)
point2 = (1.500795, 0)
point3 = (0.886095, 0.354438)
point4 = (0, 0.354438)

# Sketch the parallelogram using the defined points
parallelogram = cq.Workplane("XY").polyline([point1, point2, point3, point4]).close()

# Extrude the parallelogram to the specified height
extruded_parallelogram = parallelogram.extrude(0.425326)

# Define the dimensions of the inner square
square_width = 0.306589
square_height = 0.25874

# Create the square shape
square = cq.Workplane("XY").rect(square_width, square_height)

# Position the square centrally within the parallelogram
# Note: CadQuery does not support direct alignment and centering of shapes.
#        We will use the center of the bounding box of the extruded parallelogram as a reference.
bounding_box = extruded_parallelogram.val().BoundingBox()
center_x = (bounding_box.xmin + bounding_box.xmax) / 2
center_y = (bounding_box.ymin + bounding_box.ymax) / 2
square = square.translate((center_x - square_width/2, center_y - square_height/2, 0))

# Negatively extrude the square through the parallelogram
hole = square.extrude(-0.425326)

# Combine the extruded parallelogram and the square hole
final_object = extruded_parallelogram.cut(hole)

# Export the final object as an STL file
final_object.val().exportStl("Const.stl")