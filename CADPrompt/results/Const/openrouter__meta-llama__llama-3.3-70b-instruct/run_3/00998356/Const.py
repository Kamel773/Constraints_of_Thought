from cadquery import cq

# Step 1: Create an isosceles triangle sketch with specified dimensions
base_length = 1.19143
height = 0.85714
triangle = cq.Workplane('XY').polygon(3, base_length)

# Step 2: Extrude the triangle to create a 3D object
extruded_triangle = triangle.extrude(height)

# Step 3: Round the edges of the two bottom corners of the triangle
inner_radius = 0.094286
outer_diameter = 0.214604
rounded_triangle = extruded_triangle.fillet(inner_radius)

# Step 4: Cut off the top corner of the triangle to create a flat edge
cut_height = 0.85714
flat_edge = rounded_triangle.faces('>Z').workplane().split(cq.Workplane('XY').line((0, -cut_height), (base_length, -cut_height)).close())

# Step 5: Sketch small circular holes near each corner of the triangle
hole_diameter = 0.094286
holes = flat_edge.faces('>Z').workplane().moveTo(-base_length/2, -height).circle(hole_diameter/2).extrude(-0.01).moveTo(base_length/2, -height).circle(hole_diameter/2).extrude(-0.01)

# Step 6: Extrude the sketch to form the 3D object
extrude_height = 0.085714
object_3d = holes

# Step 7: Cut a rectangular section from the top flat edge
rectangular_section = object_3d.faces('>Z').workplane().rect(0.2, 0.1).cutThruAll()

# Step 8: Cut a cylindrical hole near the base center
cylindrical_hole = rectangular_section.faces('<Z').workplane().circle(0.05).cutThruAll()

# Step 9: Rotate and translate the final object to align and position it
final_object = cylindrical_hole.rotate((0, 0, 0), (0, 0, 1), 45).translate((0, 0, 1))

# Export the final object as STL
final_object.val().exportStl('Const.stl')