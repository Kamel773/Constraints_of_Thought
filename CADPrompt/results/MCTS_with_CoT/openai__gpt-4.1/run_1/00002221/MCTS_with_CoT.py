import cadquery as cq
# Dimensions
rect_length = 0.0625
rect_width = 0.75
rect_height = 0.0034
# First rectangle: XY plane
rect1 = (
    cq.Workplane("XY")
    .center(rect_length/2, rect_width/2)
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)
# Second rectangle: YZ plane, aligned along Y edge of first rectangle
# We'll rotate a rectangle from XY to YZ, then position it so its wide (0.75) edge touches the 0.75 edge of rect1, and the 0.0625 thickness sits vertically, forming a right angle
# The base of rect2 will share the edge y=0 of rect1
rect2 = (
    cq.Workplane("YZ")
    .center(rect_width/2, rect_length/2)
    .rect(rect_width, rect_length)
    .extrude(rect_height)
    .translate((0, 0, 0))
)
# Shift rect2 so that its bottom (in Z) is flush with XY plane (i.e., z=0)
# But since it was extruded along Z in the YZ plane, it already starts at z=0
# Now fuse the two solids
result = rect1.union(rect2)
result.val().exportStl("MCTS_with_CoT.stl")