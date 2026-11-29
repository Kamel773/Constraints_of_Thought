import cadquery as cq
# Dimensions
length = 0.0625
width = 0.75
height = 0.0034
# First rectangle (floor)
floor = cq.Workplane("XY").box(length, width, height)
# Second rectangle (wall), positioned to share the long edge and stand perpendicular
wall = (
    cq.Workplane("XY")
    .workplane(offset=height / 2)
    .transformed(rotate=(90, 0, 0))
    .box(length, width, height)
    .translate((0, width / 2 + height / 2, height / 2))
)
# Combine
result = floor.union(wall)
result.val().exportStl("MCTS_with_Const.stl")