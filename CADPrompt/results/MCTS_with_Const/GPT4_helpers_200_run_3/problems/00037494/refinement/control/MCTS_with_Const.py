import cadquery as cq
outer_size = 0.23077
thickness = 0.023077
inner_size = outer_size - 2 * thickness
length = 0.75
result = cq.Workplane('XZ').center(0, 0).rect(outer_size, outer_size).extrude(length)
result = result.faces('>Y').workplane(centerOption='CenterOfMass').rect(inner_size, inner_size).cutBlind(-length)
result.val().exportStl("MCTS_with_Const.stl")