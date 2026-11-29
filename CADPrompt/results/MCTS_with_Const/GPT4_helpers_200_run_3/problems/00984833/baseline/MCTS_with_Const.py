import cadquery as cq
# Dimensions
length = 0.475652
width_base = 0.049547
width_upper = 0.198188
height = 0.317101

# Create the base rectangle and extrude
result = cq.Workplane("XY").rect(length, width_base).extrude(height)

# Create the upper tier (centered on top of the base)
result = result.faces("+Z").workplane().rect(length, width_upper).extrude(height)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")