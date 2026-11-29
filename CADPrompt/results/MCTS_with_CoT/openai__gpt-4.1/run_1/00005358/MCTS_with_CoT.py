import cadquery as cq
outer_diameter = 1.5
inner_diameter = 1.45232
height = 0.01463
fillet_radius = 0.002
ring = cq.Workplane('XY').circle(outer_diameter/2).circle(inner_diameter/2).extrude(height)
ring = ring.edges('>Z').fillet(fillet_radius)
ring.val().exportStl('MCTS_with_CoT.stl')