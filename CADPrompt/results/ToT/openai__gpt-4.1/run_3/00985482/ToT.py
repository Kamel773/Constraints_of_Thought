import cadquery as cq

# Dimensions for the outer trapezoid
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823

# Define the four outer points (clockwise from bottom left)
p0 = (0, 0)  # bottom left
p1 = (length, 0)  # bottom right
p2 = (length - right_margin, width)  # top right
p3 = (left_margin, width)  # top left

# Create the outer trapezoid wire
outer_trapezoid = cq.Workplane("XY").polyline([p0, p1, p2, p3, p0]).close()

# Extrude the outer trapezoid
outer_solid = outer_trapezoid.extrude(height)

# Offset for the inner trapezoidal hole
offset = 0.047166

# Calculate the inner trapezoid's corner points
inner_p0 = (p0[0] + offset, p0[1] + offset)
inner_p1 = (p1[0] - offset, p1[1] + offset)
inner_p2 = (p2[0] - offset, p2[1] - offset)
inner_p3 = (p3[0] + offset, p3[1] - offset)

# Create the inner trapezoidal wire (for the hole)
inner_trapezoid = cq.Workplane("XY").polyline([inner_p0, inner_p1, inner_p2, inner_p3, inner_p0]).close()

# Move to the top face and cut the hole through
result = outer_solid.cut(
    inner_trapezoid.extrude(height + 1e-3)  # slightly overshoot to ensure through cut
)

# Export as STL
result.val().exportStl("ToT.stl")