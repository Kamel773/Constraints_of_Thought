import cadquery as cq
outer_diameter = 1.5
height = 0.26068
hole_reduction = 0.013033
inner_diameter = outer_diameter - 2 * hole_reduction
ring = cq.Workplane('XY').circle(outer_diameter / 2).circle(inner_diameter / 2).extrude(height)
ring = ring.rotate((0, 0, 0), (1, 0, 0), 90)
ring = ring.translate((0, height / 2, 0))
ring.val().exportStl('MCTS_with_CoT.stl')