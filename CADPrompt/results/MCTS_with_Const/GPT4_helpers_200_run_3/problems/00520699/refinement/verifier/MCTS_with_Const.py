import cadquery as cq
base_diameter = 0.15
base_height = 0.0375
rect_length = 0.691425
rect_width = 0.093715
rect_height = 0.02625
cylinder = cq.Workplane('XY').circle(base_diameter/2).extrude(base_height)
rect_y_shift = (base_diameter/2) + (rect_width/2)
rectangle = (
    cq.Workplane('XY')
    .workplane(offset=base_height)
    .transformed(offset=(rect_length/2, rect_y_shift, 0))
    .box(rect_length, rect_width, rect_height, centered=(True, True, False))
)
result = cylinder.union(rectangle)
result = result.rotate((0,0,0),(1,0,0),90)
result.val().exportStl("MCTS_with_Const.stl")