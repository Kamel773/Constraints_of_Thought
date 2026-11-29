import cadquery as cq

main_length = 1.05
main_width = 0.375
main_height = 0.9
groove_length = 0.6
groove_width = 0.15
groove_height = main_height
result = cq.Workplane("XY").box(main_length, main_width, main_height)
result = result.faces("<X").workplane(centerOption="CenterOfBoundBox").rect(groove_length, groove_width).extrude(-groove_height)
result = result.faces(">X").workplane(centerOption="CenterOfBoundBox").rect(groove_length, groove_width).extrude(groove_height)
result.val().exportStl("MCTS_with_Const.stl")