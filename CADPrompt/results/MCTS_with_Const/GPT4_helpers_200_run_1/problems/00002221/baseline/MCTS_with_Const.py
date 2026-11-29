import cadquery as cq
# Dimensions
length = 0.0625
width = 0.75
height = 0.0034
# First rectangle on XY plane
rect1 = cq.Workplane('XY').box(length, width, height)
# Second rectangle: perpendicular, shares long edge, sits on YZ plane
# To share the long (0.75) edge, align one long edge of each solid
# Place origin at center of first box, so its top face is at Z=+height/2, bottom at Z=-height/2
# Place the second so its bottom face is flush with the side of the first rectangle
# Since its width is 0.75, we rotate it 90 deg about X, and move it so its long edge aligns with that of the first
rect2 = (cq.Workplane('XY')
    .box(length, width, height)
    .rotate((0,0,0), (1,0,0), 90)
    .translate((0, width/2 + height/2, 0))
)
# Combine them
result = rect1.union(rect2)
result.val().exportStl("MCTS_with_Const.stl")