import cadquery as cq
length = 0.0625
width = 0.75
height = 0.0034
# First rectangle (floor)
floor = cq.Workplane("XY").rect(length, width).extrude(height)
# Second rectangle (wall), standing up, sharing the long edge
offset_x = length / 2
offset_y = width / 2
# Position wall so its bottom edge perfectly aligns with floor's long edge and is perpendicular
wall = (
    cq.Workplane("XY")
    .transformed(offset=(offset_x, offset_y, 0), rotate=(0, 0, 90))
    .rect(length, width)
    .extrude(height)
)
# Fuse both rectangles
result = floor.union(wall)
result.val().exportStl("MCTS_with_Const.stl")