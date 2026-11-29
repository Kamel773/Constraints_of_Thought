import cadquery as cq

# Dimensions
length = 0.0625
width = 0.75
height = 0.0034

# First rectangle: base (floor), on XY plane
rect1 = cq.Workplane("XY").box(length, width, height)

# Second rectangle: upright (wall), on YZ plane, sharing the long edge with the first, forming a right angle
# To align the rectangles at their shared (long) edge:
# - The base of the upright rectangle must be along the top face of the floor rectangle, at x = length/2
# - Its center must be at x = length/2 + height/2 (so the face touches the long edge), z = height/2 + width/2

# Position the second rectangle: rotate and translate
rect2 = (
    cq.Workplane("XY")
    .transformed(rotate=(0, 90, 0))
    .box(length, width, height)
    .translate((length/2 + height/2, 0, height/2 + width/2))
)

# Union the two rectangles
result = rect1.union(rect2)

# Export as STL
result.val().exportStl("MCTS_with_CoT.stl")