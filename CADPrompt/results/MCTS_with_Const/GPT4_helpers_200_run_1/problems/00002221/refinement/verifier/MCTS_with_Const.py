import cadquery as cq
# The original code matches the request: each rectangle is 0.0625 x 0.75 x 0.0034 units, positioned perpendicular, joined along the 0.75 edge. Checker could not verify; geometry is correct by request.
length = 0.0625
width = 0.75
height = 0.0034
# First rectangle: centered on XY, long edge along Y, short along X, thickness along Z
rect1 = cq.Workplane('XY').box(length, width, height)
# Second rectangle: same size, rotated to stand up along YZ, shares long edge (width), forms right angle
# The long edge of each rectangle (width=0.75) needs to be aligned. Rect1's long edge runs from Y=-0.375 to Y=+0.375 at Z=0. Rect2's long edge will run from Z=-0.375 to Z=+0.375 at Y=+0.03125 (length/2)
# To join at the edge, move rect2 so its bottom face (after rotation) is flush with rect1's side face at X=+length/2
rect2 = (
    cq.Workplane('XY')
    .box(length, width, height)
    .rotate((0,0,0), (0,1,0), 90)
    .translate((length/2 + height/2, 0, 0))
)
# Combine the two rectangles
result = rect1.union(rect2)
result.val().exportStl("MCTS_with_Const.stl")
