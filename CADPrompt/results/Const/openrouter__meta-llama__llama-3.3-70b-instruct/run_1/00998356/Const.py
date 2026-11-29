# Import the necessary module
from cadquery import cq

# Step 1: Sketch an isosceles triangle with specified base and height
base_length = 1.19143
height = 0.85714
triangle = cq.Workplane('XY').moveTo(0, 0).lineTo(base_length / 2, height).lineTo(base_length, 0).close()

# Step 2: Extrude the sketch to form a 3D object
extrude_height = 0.085714
triangle = triangle.extrude(extrude_height)

# Step 3: Round the edges of the two bottom corners
inner_radius = 0.094286
triangle = triangle.edges('#Z and >Z').fillet(inner_radius)

# Step 4: Cut off the top corner to create a flat edge
-cut_height = 0.85714
-is_straight = True
#triangle = triangle.faces('>Z').wire().moveTo(base_length / 2, cut_height).lineTo(0, 0).lineTo(base_length, 0).close()

# Step 5: Sketch small circular holes near each corner
hole_diameter = 0.094286
num_holes = 3
holes = []
for i in range(num_holes):
    x = [0, base_length / 2, base_length][i]
    y = [0, height, 0][i]
    hole = cq.Workplane('XY').moveTo(x, y).circle(hole_diameter / 2).extrude(-0.1)
    holes.append(hole)

# Step 6: Cut a rectangular section from the top flat edge
rect_width = 0.5
rect_depth = 0.2
rect_position = 'top_edge'
triangle = triangle.faces('>Z').wire().moveTo(base_length / 2 - rect_width / 2, extrude_height).lineTo(base_length / 2 + rect_width / 2, extrude_height).lineTo(base_length / 2 + rect_width / 2, extrude_height - rect_depth).lineTo(base_length / 2 - rect_width / 2, extrude_height - rect_depth).close().cutThruAll()

# Step 7: Cut a cylindrical hole near the base center
cyl_radius = 0.1
cyl_height = 0.5
cyl_position = 'base_center'
triangle = triangle.faces('<Z').moveTo(base_length / 2, 0).circle(cyl_radius).extrude(cyl_height)

# Step 8: Rotate and translate the object to the required position
rotation_angle = 45
translation_vector = [1, 2, 3]
object = triangle.rotate((0, 0, 1), rotation_angle).translate(translation_vector)

# Export the object as STL
object.val().exportStl('Const.stl')