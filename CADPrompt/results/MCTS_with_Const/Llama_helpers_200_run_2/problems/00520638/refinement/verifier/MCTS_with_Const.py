import cadquery as cq
from cadquery import Vector
# Define the dimensions
length = 1.10769
width = 0.474725
height = 0.18989
cylinder_diameter = length / 2
cylinder_height = width
connector_diameter = cylinder_diameter
connector_height = cylinder_height / 2
inner_cylinder_diameter = 0.194358
inner_box_length = inner_cylinder_diameter
inner_box_width = inner_cylinder_diameter
inner_box_height = cylinder_height + connector_height + height
# Create the base box
base_box = cq.Workplane("XY").box(length, width, height)
# Create the cylindrical shape
cylinder = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)
# Position the cylinder on top of the base box
cylinder = cylinder.translate(Vector(0, 0, height))
# Create the connector box
connector_box = cq.Workplane("XY").circle(connector_diameter / 2).extrude(connector_height)
# Position the connector box on top of the cylinder
connector_box = connector_box.translate(Vector(0, 0, height + cylinder_height))
# Combine the base box, cylinder, and connector box
assembly = base_box.union(cylinder).union(connector_box)
# Create the inner cylinder
inner_cylinder = cq.Workplane("XY").circle(inner_cylinder_diameter / 2).extrude(cylinder_height + connector_height + height)
# Position the inner cylinder to cut through the center
inner_cylinder = inner_cylinder.translate(Vector(0, 0, height / 2 + cylinder_height / 2 + connector_height / 2))
# Create the inner box
inner_box = cq.Workplane("XY").box(inner_box_length, inner_box_width, inner_box_height)
# Position the inner box to cut through the center
inner_box = inner_box.translate(Vector(0, 0, height / 2 + cylinder_height / 2 + connector_height / 2))
# Subtract the inner cylinder and inner box from the assembly
result = assembly.cut(inner_cylinder).cut(inner_box)
# Create the arm shaped like a polyline
arm = cq.Workplane("XY").polyline([(0, 0.316484), (-0.056, 0.483119), (length / 2, 0.613244), (length / 2, 0.434708)]).close().extrude(width)
# Add the arm to the result
result = result.union(arm)
# Export the final solid
result.val().exportStl("MCTS_with_Const.stl")