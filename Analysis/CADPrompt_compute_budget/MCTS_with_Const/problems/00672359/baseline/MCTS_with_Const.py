import cadquery as cq

# Parameters
side = 0.32592
extrude_height = 0.023387

# Create the base workplane
wp = cq.Workplane("XY")

# Draw the square (lower left at (0,0))
square_pts = [
    (0, 0),
    (side, 0),
    (side, side),
    (0, side)
]

# Draw the right triangle attached to the top edge of the square
triangle_pts = [
    (0, side),                 # matches top-left of square
    (side, side),             # matches top-right of square
    (side, side + side)       # the right angle vertex up from (side, side)
]

profile = (
    wp.polyline(square_pts).close()
      .polyline([triangle_pts[0], triangle_pts[1], triangle_pts[2], triangle_pts[0]]).close()
)

# Extrude the combined profile
result = profile.extrude(extrude_height)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")