import cadquery as cq
outer_diameter = 1.0
small_hole_dia = 0.332143
large_hole_dia = 0.728571
first_height = 0.242143
second_height = 0.321568
pipe_wall = (outer_diameter - small_hole_dia) / 2
result = cq.Workplane('XY').circle(outer_diameter / 2).circle(small_hole_dia / 2).extrude(first_height)
result = result.workplane(offset=first_height).circle(outer_diameter / 2).circle(large_hole_dia / 2).extrude(second_height)
result.val().exportStl("MCTS_with_CoT.stl")