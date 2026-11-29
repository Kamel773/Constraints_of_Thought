import cadquery as cq

# Dimensions
length = 0.0625
width = 0.75
height = 0.0034

# First rectangle: on XY plane, centered at origin
rect1 = cq.Workplane("XY").rect(length, width).extrude(height)

# Second rectangle: on YZ plane, needs to be positioned so its long edge (width) aligns and touches the long edge of the first rectangle at a right angle
# It is created centered on the YZ plane, so its 'length' runs along Y, 'width' along Z
# We need to rotate it 90 deg about X, then translate it so its "bottom" long edge is coincident with the top surface of the first rectangle, and its short edge is aligned
# The center of rect1 is at (0, 0, height/2). Its "top" long edge is at z=height
# The center of rect2 should be at (length/2, 0, height + width/2)

# Create on YZ, rotate to be perpendicular, then move into position
rect2 = (
    cq.Workplane("YZ")
    .rect(length, width)
    .extrude(height)
    .rotate((0,0,0), (1,0,0), 90)
    .translate((length/2, 0, height + width/2))
)

# Combine both rectangles
result = rect1.union(rect2)

# Export
result.val().exportStl("MCTS_with_CoT.stl")