from cadquery import cq

# Step 1: Create a circle with a specified diameter
circle = cq.Workplane("XY").circle(0.358436 / 2).extrude(0.029536)

# Step 2: Sketch a long thin rectangle with specified dimensions
length = 0.192347
width = 0.592709
height = 7 * width
rectangle = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 3: Position the rectangle at the edge of the circle with a specified overlap
overlap = 0.02193
circle_center = (0, 0)
rectangle_position = (circle_center[0], circle_center[1] + (0.358436 / 2) - overlap)
positioned_rectangle = rectangle.translate((rectangle_position[0], rectangle_position[1], 0))

# Step 4: Create a small circular hole near the top edge of the rectangle
hole_diameter = 0.052367
distance_from_edge = 0.048552
hole_position = (rectangle_position[0], rectangle_position[1] + height - distance_from_edge)
hole = cq.Workplane("XY").circle(hole_diameter / 2).extrude(0.029536).translate((hole_position[0], hole_position[1], 0))

# Step 5: Ensure the sketch forms a closed area
# This step is implicitly handled by CadQuery's geometry creation functions

# Step 6: Extrude the sketch to a specified depth
extrude_depth = 0.029536
thermometer = circle.union(positioned_rectangle).cut(hole)

# Export the final solid object as an STL file
thermometer.val().exportStl("Const.stl")