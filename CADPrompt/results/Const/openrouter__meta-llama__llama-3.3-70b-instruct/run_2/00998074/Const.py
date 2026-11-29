from cadquery import cq

# Step 1: Create a circle with a specified diameter
radius = 0.358436 / 2
circle = cq.Workplane("XY").circle(radius).extrude(0.1)

# Step 2: Sketch a long thin rectangle with specified dimensions
length = 0.192347
width = 0.592709
height = 7 * width
rectangle = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 3: Position the rectangle at the edge of the circle with a specified overlap
overlap = 0.02193
circle_center = (0, 0)
rectangle_center = (0.358436 / 2 - overlap, 0)
positioned_rectangle = rectangle.translate(rectangle_center)

# Step 4: Create a small circular hole near the top edge of the rectangle
distance_from_edge = 0.048552
hole_diameter = 0.052367
hole = cq.Workplane("XY").circle(hole_diameter / 2).extrude(height)
positioned_hole = hole.translate((0, width / 2 - distance_from_edge, height - hole_diameter / 2))

# Step 5: Ensure the sketch forms a closed area
# This step is not directly implemented in code as it's a design constraint

# Step 6: Extrude the sketch to a specified depth
depth = 0.029536
result = (circle + positioned_rectangle - positioned_hole)
final_result = result.val().extrude(depth)
final_result.exportStl("Const.stl")