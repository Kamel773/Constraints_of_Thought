import cadquery as cq

# Parameters
square_side = 0.32592
extrude_height = 0.023387

# Square corners (origin at (0,0))
p0 = (0, 0)
p1 = (square_side, 0)
p2 = (square_side, square_side)
p3 = (0, square_side)

# Triangle: right-angle at p2, attached to square's top edge (p2-p3)
# The triangle's right-angle edges are the square's side length.
# Place the third point (p4) such that triangle is right-angled at p2,
# edges p2-p4 and p2-p3 are both length square_side and perpendicular.
# Calculate p4 by moving from p2 by (square_side, 0) rotated 90deg counterclockwise (i.e., (0, square_side) from p2):
p4 = (p2[0], p2[1] + square_side)  # (square_side, square_side + square_side)

# Define the profile as a closed wire: square + triangle
profile_pts = [p0, p1, p2, p4, p3]

# Build the 2D profile
result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("Const.stl")