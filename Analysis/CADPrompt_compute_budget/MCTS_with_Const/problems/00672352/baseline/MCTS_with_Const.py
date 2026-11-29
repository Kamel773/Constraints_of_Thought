import cadquery as cq
length = 0.75
width = 0.375
height = 0.015611
hole_dia = 0.09375
padding = 0.015625
rect_origin_x = -length/2
rect_origin_y = -width/2
hole_x = rect_origin_x + length - padding
hole_y = rect_origin_y + width - padding
result = (
    cq.Workplane('XY')
    .box(length, width, height)
    .faces('>Z')
    .workplane()
    .center(hole_x, hole_y)
    .hole(hole_dia)
)
result.val().exportStl("MCTS_with_Const.stl")