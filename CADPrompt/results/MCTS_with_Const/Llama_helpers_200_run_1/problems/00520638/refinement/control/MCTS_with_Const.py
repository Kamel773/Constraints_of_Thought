import cadquery as cq
from cadquery import selectors

defined_length = 1.10769
defined_width = 0.474725
defined_height = 0.18989
cylinder_diameter = defined_length / 2
cylinder_height = defined_width
connector_diameter = cylinder_diameter
connector_height = cylinder_height / 2
inner_cylinder_diameter = 0.194358
inner_box_size = inner_cylinder_diameter

base_box = cq.Workplane('XY').box(defined_length, defined_width, defined_height)
cylinder = base_box.faces('>Z').workplane().circle(cylinder_diameter / 2).extrude(cylinder_height)
connector = cylinder.faces('>Z').workplane().circle(connector_diameter / 2).extrude(connector_height)
assembly = base_box.union(cylinder).union(connector)
inner_cylinder = assembly.faces('>Z').workplane().circle(inner_cylinder_diameter / 2).extrude(cylinder_height + connector_height)
assembly = assembly.cut(inner_cylinder)
inner_box = assembly.faces('>Z').workplane(inplace=True).rect(inner_box_size, inner_box_size).extrude(cylinder_height + connector_height)
assembly = assembly.cut(inner_box)
arm_points = [(0, 0.316484), (-0.056, 0.483119), (defined_length/2, 0.613244), (defined_length/2, 0.434708)]
arm = cq.Workplane('XY').polyline(arm_points).close().extrude(defined_width)
result = assembly.union(arm)
result = result.rotate((0, 0, 0), (0, 0, 1), 0).translate((0, 0, 0))
result.val().exportStl("MCTS_with_Const.stl")