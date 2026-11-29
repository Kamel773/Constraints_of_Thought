import cadquery as cq

# Parameters
square_size = 1.5
extrude_height = 0.09375
triangle_base = 1.125
triangle_height = 1.3125

# 1. Create the square base
# We'll work in the XY plane, lower left at (0,0)
base = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(extrude_height)
)

# 2. Define the triangle cutout profile
# The square's bottom-right corner is at (square_size/2, -square_size/2)
# But since the rectangle is centered at (0,0), the corners are:
# Lower left: (-square_size/2, -square_size/2)
# Lower right: ( square_size/2, -square_size/2)
# Upper right: ( square_size/2,  square_size/2)
# Upper left: (-square_size/2,  square_size/2)

# The triangle right angle is at (square_size/2, -square_size/2)
# Its base goes left along the bottom edge, its height goes up along the right edge
triangle_pts = [
    (square_size/2, -square_size/2),  # Right angle at bottom-right corner
    (square_size/2 - triangle_base, -square_size/2),  # Move left along bottom edge
    (square_size/2, -square_size/2 + triangle_height),  # Move up along right edge
]

# 3. Create the triangle as a solid for cutting
triangle_cut = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
    .extrude(extrude_height)
)

# 4. Subtract the triangle from the base
result = base.cut(triangle_cut)

# 5. Export as STL
result.val().exportStl("Const.stl")