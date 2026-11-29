import cadquery as cq

# Step 1: Define dimensions
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.077855

# Step 2: Create the base box
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Step 3: Fillet the four vertical edges along the length
# The fillet operation failed because the fillet radius is too large for the given box width.
# The width is only 0.004152, which is much less than the fillet radius (0.077855).
# The fillet radius must be less than half the width (and less than half the height) at the edge location.
# Let's reduce the fillet radius to a safe value (for example, width/2 * 0.9)
safe_fillet_radius = min(width, height) * 0.4

result = result.edges("|Z and (>X or <X)").fillet(safe_fillet_radius)

# Export the solid to STL
result.val().exportStl("Const.stl")