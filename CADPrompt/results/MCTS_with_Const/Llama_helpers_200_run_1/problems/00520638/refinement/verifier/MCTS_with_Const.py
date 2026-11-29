import cadquery as cq
from cadquery import selectors
# Define the base box dimensions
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
# Add the cylindrical shape
cylinder = base_box.faces('>Z').workplane().circle(cylinder_diameter / 2).extrude(cylinder_height)
# Create the connector box
connector = cylinder.faces('>Z').workplane().circle(connector_diameter / 2).extrude(connector_height)
# Combine the base box, cylinder, and connector
assembly = base_box.union(cylinder).union(connector)
# Subtract the inner cylinder
inner_cylinder = assembly.faces('>Z').workplane().circle(inner_cylinder_diameter / 2).extrude(cylinder_height + connector_height + height)
assembly = assembly.cut(inner_cylinder)
# Create the inner box
inner_box = cq.Workplane('XY').rect(inner_box_size, inner_box_size).extrude(height + cylinder_height + connector_height)
assembly = assembly.cut(inner_box)
# Create the arm shaped like a polyline
arm_points = [(0, 0.316484), (-0.056, 0.483119), (length/2, 0.613244), (length/2, 0.434708)]
arm = cq.Workplane('XY').polyline(arm_points).close().extrude(width)
# Add the arm to the assembly
result = assembly.union(arm)
# Export the final solid
result.val().exportStl("MCTS_with_Const.stl")