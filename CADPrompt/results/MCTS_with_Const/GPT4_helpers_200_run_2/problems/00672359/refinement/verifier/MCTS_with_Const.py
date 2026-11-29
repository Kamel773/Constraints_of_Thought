import cadquery as cq

# Dimension constants
square_side = 0.32592
extrude_height = 0.023387

# Define all profile points in sequence, starting from (0,0)
# Square: p0 -> p1 -> p2 -> p3
# Triangle: p3 -> p4 -> p2 to close
p0 = (0, 0)  # lower-left
p1 = (square_side, 0)  # lower-right
p2 = (square_side, square_side)  # upper-right
p3 = (0, square_side)  # upper-left
p4 = (square_side, square_side + square_side)  # triangle's top (right) vertex

# The correct order is: lower-left, lower-right, upper-right, triangle tip, upper-left, back to lower-left
points = [p0, p1, p2, p4, p3]

# Create a single closed wire from these points
profile = cq.Workplane("XY").polyline(points).close()

# Extrude
result = profile.extrude(extrude_height)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
