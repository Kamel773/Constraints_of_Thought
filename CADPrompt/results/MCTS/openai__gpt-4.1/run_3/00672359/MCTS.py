import cadquery as cq

# Parameters
side = 0.32592  # Side length of the square and triangle legs
extrude_height = 0.023387

# Start with a blank workplane
wp = cq.Workplane("XY")

# Draw the square at the origin (bottom-left at (0,0))
square_pts = [
    (0, 0),
    (side, 0),
    (side, side),
    (0, side)
]

# Draw the right triangle above the square, attached at the top edge
# Place one right-angle vertex at (0, side), second at (side, side),
# and the third (the triangle's apex) at (side, side + side)
triangle_pts = [
    (0, side),                # left-top of square
    (side, side),            # right-top of square
    (side, side + side)      # apex above right-top
]

# Combine square and triangle into a single closed profile
profile = (
    wp.moveTo(*square_pts[0])
      .polyline(square_pts[1:])
      .close()
      .moveTo(*triangle_pts[0])
      .polyline(triangle_pts[1:])
      .close()
)

# Extrude the combined profile
solid = profile.extrude(extrude_height)

# Export as STL
solid.val().exportStl("MCTS.stl")