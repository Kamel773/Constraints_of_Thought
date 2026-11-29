import cadquery as cq
outer_diameter = 1.5
height = 0.26068
reduction = 0.013033
inner_diameter = outer_diameter - 2 * reduction
# Create a ring in XZ plane, extrude along Y (height)
result = cq.Workplane('XZ').circle(outer_diameter/2).circle(inner_diameter/2).extrude(height)
result.val().exportStl("MCTS_with_Const.stl")