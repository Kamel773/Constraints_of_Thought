import cadquery as cq
# Define the dimensions
length = 1.10769
width = 0.474725
height = 0.18989
cylinder_diameter = length / 2
cylinder_height = width
connector_diameter = cylinder_diameter
connector_height = cylinder_height / 2
inner_cylinder_diameter = 0.194358
inner_box_size = inner_cylinder_diameter
# Create the base box
base_box = cq.Workplane('XY').box(length, width, height)
# Create the cylindrical shape
cylinder = cq.Workplane('XY').circle(cylinder_diameter / 2).extrude(cylinder_height)
# Position the cylinder on top of the base box
cylinder = cylinder.translate((0, 0, height))
# Create the connector box
connector_box = cq.Workplane('XY').box(connector_diameter, connector_diameter, connector_height).fillet(0.01)
# Position the connector box on top of the cylinder
connector_box = connector_box.translate((0, 0, cylinder_height + height))
# Create the inner cylinder
inner_cylinder = cq.Workplane('XY').circle(inner_cylinder_diameter / 2).extrude(cylinder_height + connector_height + height)
# Create the inner box
inner_box = cq.Workplane('XY').box(inner_box_size, inner_box_size, inner_box_size).translate((0, 0, height + cylinder_height / 2))
# Combine all the shapes
result = base_box.union(cylinder).union(connector_box)
# Subtract the inner shapes
result = result.cut(inner_cylinder).cut(inner_box)
# Create the arm shaped like a polyline
arm = cq.Workplane('XY').polyline([(0, 0.316484), (-0.056, 0.483119), (length/2, 0.613244), (length/2,.434708)]).close().extrude(width)
# Add the arm to the result
result = result.union(arm.translate((0, width/2, 0)))
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")