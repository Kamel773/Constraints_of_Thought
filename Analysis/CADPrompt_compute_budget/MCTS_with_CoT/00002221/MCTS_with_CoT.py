import cadquery as cq
# Dimensions
length = 0.0625
width = 0.75
height = 0.0034
# First rectangle (floor)
floor = cq.Workplane('XY').rect(length, width).extrude(height)
# Second rectangle (wall), to be placed perpendicular and flush at the long edge
# Place its bottom edge at the rightmost long edge of the first rectangle, and rotate 90 deg around X
wall = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
    .rotate((0, 0, 0), (1, 0, 0), 90)
    .translate((0, width/2 + height/2, height/2))
)
# The first rectangle is at Z=0, centered; the wall is now at X=0, Y=+width/2+height/2, and runs vertically.
# Union them
tag = floor.union(wall)
tag.val().exportStl("MCTS_with_CoT.stl")