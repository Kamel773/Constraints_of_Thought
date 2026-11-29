import cadquery as cq
length = 0.0625
width = 0.75
height = 0.0034
floor = cq.Workplane("XY").box(length, width, height)
wall = (
    cq.Workplane("XY")
    .workplane(offset=height / 2)
    .transformed(rotate=(90, 0, 0))
    .box(length, width, height)
    .translate((0, (width / 2) + (height / 2), height / 2))
)
result = floor.union(wall)
result.val().exportStl("MCTS_with_Const.stl")