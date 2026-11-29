import cadquery as cq
length = 0.0625
width = 0.75
height = 0.0034
rect1 = cq.Workplane('XY').box(length, width, height)
rect2 = (cq.Workplane('XY')
    .box(length, width, height)
    .rotate((0,0,0), (1,0,0), 90)
    .translate((0, (width + height) / 2, 0))
)
result = rect1.union(rect2)
result.val().exportStl("MCTS_with_Const.stl")