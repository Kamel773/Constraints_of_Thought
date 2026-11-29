import cadquery as cq
outer_diameter = 1.5
height = 0.26068
wall_thickness = 0.013033
inner_diameter = outer_diameter - 2 * wall_thickness
# Extrude along the y-axis: set workplane to XZ and extrude along positive y
result = cq.Workplane("XZ").circle(outer_diameter / 2).circle(inner_diameter / 2).extrude(height)
result.val().exportStl("MCTS_with_Const.stl")
