import cadquery as cq
outer_diameter = 1.5
ring_thickness = 0.203459
height = 0.00656
inner_diameter = outer_diameter - 2 * ring_thickness
ring_2d = cq.Workplane('XZ').circle(outer_diameter / 2).circle(inner_diameter / 2)
ring_3d = ring_2d.extrude(height, both=False)
result = ring_3d.translate((height / 2, 0, 0))
result.val().exportStl("MCTS_with_Const.stl")