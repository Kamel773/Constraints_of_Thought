import cadquery as cq
from cadquery import Workplane

# Define the dimensions
base_length = 1.19143
height = 0.85714
inner_radius = 0.094286
outer_diameter = 0.214604
corner_cut_height = 0.85714
hole_diameter = 0.094286
extrude_height = 0.085714

# Create a new workplane
wp = Workplane('XY')

# Sketch the isosceles triangle
triangle = wp.moveTo(-base_length/2, 0).lineTo(base_length/2, 0).lineTo(0, height).close()

# Round the edges of the two bottom corners
rounded_triangle = triangle.fillet(inner_radius)

# Cut off the top corner of the triangle
flat_edge_triangle = rounded_triangle.faces('<Z').wire().intersect(Workplane('XY', corner_cut_height).lineTo(-base_length/2, 0).lineTo(base_length/2, 0).close())

# Sketch small circular holes near each corner
holes = flat_edge_triangle.faces().fillet(hole_diameter/2).vertices().hole(hole_diameter/2)

# Extrude the sketch to form the 3D object
extruded_object = holes.extrude(extrude_height)

# Cut a rectangular section from the top flat edge
rectangular_cut = extruded_object.faces('>Z').wire().moveTo(-base_length/4, 0).lineTo(base_length/4, 0).lineTo(base_length/4, -0.1).lineTo(-base_length/4, -0.1).close().cutBlind(-0.1)

# Cut a cylindrical hole near the base center
if outer_diameter > 0:
    cylindrical_hole = rectangular_cut.faces('<Z').hole(outer_diameter/2)
else:
    cylindrical_hole = rectangular_cut

# Rotate and translate the final object
final_object = cylindrical_hole.rotate((0,0,0), (0,0,1), 45).translate((0,0,0.1))

# Export the final solid
cq.exporters.export(final_object, 'MCTS_with_CoT.stl')