import cadquery as cq

# Dimensions (units as given)
base_length = 0.75        # X axis (side profile length)
base_height = 0.284211    # Y axis (side profile height)
width = 0.658737          # Z axis (extrusion direction)
upper_length = 0.347368   # X axis (step 2 length)
upper_height = 0.135789   # Y axis (step 2 height)

# Step 1: Draw the base rectangle (side profile)
# We'll use the XY plane, with the base at Y=0
# The base rectangle's lower left corner at (0, 0)
# The base rectangle is (length x height)

# Step 2: Draw the upper step rectangle directly above, left-aligned
# Its lower left corner is at (0, base_height)

profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(base_length, 0)                # bottom edge
    .lineTo(base_length, base_height)      # right edge up
    .lineTo(upper_length, base_height)     # step in for upper rectangle
    .lineTo(upper_length, base_height + upper_height)  # up to top of step
    .lineTo(0, base_height + upper_height)             # left edge of upper rectangle
    .close()
)

# Step 4: Extrude the profile along the Z axis (width direction)
solid = profile.extrude(width)

# Export as STL
solid.val().exportStl("Const.stl")