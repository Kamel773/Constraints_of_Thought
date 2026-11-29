import cadquery as cq

main_length = 0.036
main_width = 0.0135
main_height = 0.9
horiz_length = 0.24
horiz_width = 0.0135
horiz_thick = 0.036

main_body = cq.Workplane("XY").rect(main_length, main_width).extrude(main_height)

horiz_z = main_height - 0.15 - horiz_thick / 2
horizontal = cq.Workplane("XY").workplane(offset=horiz_z).rect(horiz_length, horiz_width).extrude(horiz_thick)

result = main_body.union(horizontal)
result.val().exportStl("MCTS_with_Const.stl")
