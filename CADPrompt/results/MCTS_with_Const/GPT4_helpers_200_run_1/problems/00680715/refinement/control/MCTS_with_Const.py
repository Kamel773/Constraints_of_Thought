import cadquery as cq
outer_diameter = 1.5
height = 0.00656
wall_thickness = 0.203459
inner_diameter = outer_diameter - 2 * wall_thickness
ring = cq.Workplane("XY").circle(outer_diameter / 2).circle(inner_diameter / 2).extrude(height)
result = ring.rotate((0, 0, 0), (0, 1, 0), 90)
result = result.translate((height / 2, 0, 0))
result.val().exportStl("MCTS_with_Const.stl")