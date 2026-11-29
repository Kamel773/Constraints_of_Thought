import cadquery as cq
length = 0.0625
width = 0.75
height = 0.0034
floor = cq.Workplane("XY").rect(length, width).extrude(height)
wall = (
    cq.Workplane("XY")
    .transformed(offset=(length/2, width/2, 0), rotate=(0, 0, 90))
    .rect(length, width)
    .extrude(height)
)
result = floor.union(wall)
result.val().exportStl("MCTS_with_Const.stl")