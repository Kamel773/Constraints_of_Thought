import cadquery as cq
outer_diameter = 1.5
height = 0.26068
reduction = 0.013033
inner_diameter = outer_diameter - 2 * reduction
outer_cyl = cq.Workplane('XY').circle(outer_diameter/2).extrude(height)
ring = outer_cyl.faces('>Y').workplane(centerOption='CenterOfMass').circle(inner_diameter/2).cutBlind(-height)
result = ring
result.val().exportStl('MCTS_with_Const.stl')