import cadquery as cq
length = 0.0625
width = 0.75
height = 0.0034
# First rectangle (floor) on XY
floor = cq.Workplane("XY").rect(length, width).extrude(height)
# Second rectangle (wall) on YZ, positioned so it stands up from the long edge of the floor
# The wall will be created on the YZ plane (origin), then moved so its bottom long edge sits perfectly along the +X edge of the floor
# The bottom of the wall aligns with the top of the floor (z=height)
wall = (
    cq.Workplane("YZ")
    .rect(length, width)
    .extrude(height)
    .translate((length/2, width/2, height))
)
result = floor.union(wall)
result.val().exportStl("MCTS_with_Const.stl")
