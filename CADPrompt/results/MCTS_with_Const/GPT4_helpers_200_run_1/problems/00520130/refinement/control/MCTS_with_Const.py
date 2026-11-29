import cadquery as cq
main_length = 1.05
main_width = 0.375
main_height = 0.9
groove_length = 0.6
groove_width = 0.15
groove_height = 0.9
main = cq.Workplane('XY').box(main_length, main_width, main_height)
# Attach grooves to left and right faces. Each groove is a rectangle extruded outward from the main body
# Place the groove rectangles so their large face is flush with the side face of the main rectangle, centered in Y and Z
# Groove along Y, extruded along X
# Left groove
left_x = -main_length/2 - groove_width/2
groove_left = (
    cq.Workplane('XY')
    .center(left_x, 0)
    .rect(groove_width, groove_length)
    .extrude(groove_height, both=False)
    .translate((0,0,0))
)
# Right groove
right_x = main_length/2 + groove_width/2
groove_right = (
    cq.Workplane('XY')
    .center(right_x, 0)
    .rect(groove_width, groove_length)
    .extrude(groove_height, both=False)
    .translate((0,0,0))
)
# Union all
result = main.union(groove_left).union(groove_right)
result.val().exportStl("MCTS_with_Const.stl")
