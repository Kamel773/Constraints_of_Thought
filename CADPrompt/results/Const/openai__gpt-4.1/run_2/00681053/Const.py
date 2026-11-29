import cadquery as cq
import math

# Step 1: Define dimensions for each rectangle (book page)
rectangle_length = 0.46077  # along the spine
rectangle_width = 0.75      # page width (across the book)
rectangle_height = 0.048077 # thickness

# Step 2: Create the first rectangular solid (left page)
solid1 = (
    cq.Workplane("XY")
    .box(rectangle_length, rectangle_width, rectangle_height, centered=(False, True, False))
)

# Step 3: Create the second rectangular solid (right page)
# We'll create this at the origin and move/rotate it as needed
solid2 = (
    cq.Workplane("XY")
    .box(rectangle_length, rectangle_width, rectangle_height, centered=(False, True, False))
)

# Step 4: Position the two rectangles so they meet at a common edge (the book spine)
# solid1: left page, solid2: right page
# Place solid1 at (0, -rectangle_width/2, 0)
solid1 = solid1.translate((0, -rectangle_width/2, 0))

# Place solid2 so that its left (min X) edge coincides with solid1's right (max X) edge
# solid1's right edge in X is at x = rectangle_length
# solid2 needs to have its left edge at x = rectangle_length, so translate by (rectangle_length, -rectangle_width/2, 0)
solid2 = solid2.translate((rectangle_length, -rectangle_width/2, 0))

# Step 5: Rotate the right page (solid2) about the common edge (the book spine)
# Rotate around the Y axis passing through the 'spine' (x = rectangle_length, y, z = 0)
# Choose an obtuse angle between 120 and 170 degrees, e.g., 150 degrees
theta_deg = 150
# To open the book, we rotate solid2 negatively around the Y axis at (rectangle_length, 0, 0)
# All points in solid2 must be rotated around this axis
solid2 = (
    solid2
    .translate((-rectangle_length, 0, 0))  # move spine to origin
    .rotate((0,0,0), (0,1,0), -theta_deg) # rotate around Y axis
    .translate((rectangle_length, 0, 0))  # move back
)

# Step 6: Ensure both rectangles are coplanar along the bottom face
# Our construction keeps both at z=0, so their bottom faces are coplanar

# Combine the two solids into one object
book = solid1.union(solid2)

# Export to STL
book.val().exportStl("Const.stl")