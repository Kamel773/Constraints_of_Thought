import cadquery as cq

# Dimension constants
square_side = 0.32592
extrude_height = 0.023387

# Points for the profile
# Start at (0,0), go counterclockwise around square, then add the triangle on top
p0 = (0, 0)  # lower-left corner
p1 = (square_side, 0)  # lower-right
p2 = (square_side, square_side)  # upper-right
p3 = (0, square_side)  # upper-left
# Triangle attached to top edge of square (p3-p2)
p4 = (0, square_side + square_side)  # left vertex of triangle above square

# Create the profile: square + triangle
profile = cq.Workplane("XY").polyline([p0, p1, p2, p3, p4, p2]).close()

# Extrude the profile
result = profile.extrude(extrude_height)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")