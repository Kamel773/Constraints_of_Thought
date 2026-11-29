import cadquery as cq

# Parameters
side = 0.86802  # side length of the square
extrude_height = 0.152284  # extrusion height
radius = side / 2

# Step 1: Create the square base sketch
# We'll position the square centered at (0,0) for convenience
square = (
    cq.Workplane("XY")
    .rect(side, side)
)

# Step 2: Draw the semi-circle
# The flat side of the semi-circle must be aligned with the top edge of the square
# The center of the semi-circle should be at the midpoint of the top edge of the square
# The top edge y-coordinate is side/2
semicircle_center_y = side / 2
semicircle = (
    cq.Workplane("XY")
    .center(0, semicircle_center_y)
    .radiusArc((radius, 0), radius)  # Start at (-radius, 0), go to (radius, 0)
    .threePointArc((0, radius), (-radius, 0))
    .close()
)

# Step 3: Combine the square and semi-circle into a single closed profile
# Use the same workplane and add the semi-circle to the square
profile = (
    cq.Workplane("XY")
    .rect(side, side)
    .center(0, semicircle_center_y)
    .radiusArc((radius, 0), radius)
    .threePointArc((0, radius), (-radius, 0))
    .close()
)

# Step 4: Extrude the 2D profile to the specified height
result = profile.extrude(extrude_height)

# Export to STL
result.val().exportStl("Const.stl")