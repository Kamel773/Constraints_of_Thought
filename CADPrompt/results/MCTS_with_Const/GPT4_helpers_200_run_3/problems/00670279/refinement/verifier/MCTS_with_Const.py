import cadquery as cq
outer_diameter = 1.5
height = 0.26068
wall_thickness = 0.013033
inner_diameter = outer_diameter - 2 * wall_thickness
result = cq.Workplane('YZ').circle(outer_diameter / 2).circle(inner_diameter / 2).extrude(height, both=False)
result.val().exportStl('MCTS_with_Const.stl')