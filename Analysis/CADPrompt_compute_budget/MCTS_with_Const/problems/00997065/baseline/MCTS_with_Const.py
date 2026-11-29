import cadquery as cq
central_length = 1.1056
central_width = 1.22951
tab_length = 1.76342
tab_width = 0.368852
extrude_depth = 0.122951
wp = cq.Workplane('XY')
main = wp.rect(central_length, central_width).extrude(extrude_depth)
tab1 = cq.Workplane('XY').moveTo(-0.5 * central_length, 0).rect(tab_width, tab_length).extrude(extrude_depth)
tab2 = cq.Workplane('XY').moveTo(0.5 * central_length, 0).rect(tab_width, tab_length).extrude(extrude_depth)
result = main.union(tab1).union(tab2)
result.val().exportStl("MCTS_with_Const.stl")