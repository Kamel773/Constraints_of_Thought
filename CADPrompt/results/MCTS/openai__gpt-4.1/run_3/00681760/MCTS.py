import cadquery as cq

# Dimensions
g_length = 0.525    # Rectangle length (X)
g_width = 0.75      # Rectangle width (Y)
g_height = 0.1125   # Rectangle/trapezium height (Z)
t_long_base = 0.525 # Trapezium longer base (matches rectangle length)
t_short_base = 0.3  # Trapezium shorter base (attached to rectangle edge)
t_height = 0.1125   # Trapezium height (vertical, matches rectangle height)

# 1. Create the rectangular base block
base = (
    cq.Workplane('XY')
    .rect(g_length, g_width)
    .extrude(g_height)
)

# 2. Create the trapezium sketch in the YZ plane (standing upright), with its shorter base at the bottom (to be attached to rectangle's top face along one long edge)
# We'll later sweep/extrude this along the width (Y axis)
# Place the origin at the bottom-left corner of the trapezium

def trapezium_profile():
    # Points for the trapezium in YZ plane (Y vertical, Z horizontal for profile)
    # Shorter base at y=0, longer base at y = t_height
    # Center longer base horizontally
    y0 = 0
    y1 = t_height
    x0 = 0
    # The longer base is centered on the shorter base
    dx = (t_long_base - t_short_base) / 2
    # Bottom left, bottom right, top right, top left
    pts = [
        (x0, y0),                      # (0, 0): bottom left
        (x0 + t_short_base, y0),       # (0.3, 0): bottom right
        (x0 + t_short_base + dx, y1),  # (0.3 + 0.1125, 0.1125): top right
        (x0 - dx, y1),                 # (0 - 0.1125, 0.1125): top left
    ]
    return pts

trapezium_pts = trapezium_profile()

# 3. Position the trapezium profile so that its shorter base is flush with one long edge of the base block (say, at Y = -g_width/2)
# The profile will be extruded along the width (Y axis), so we build the profile on the XZ plane at Y = -g_width/2 + g_height (sitting on top of the block)
# The block's top face is at Z = g_height
# The block is centered at (0,0,0); so its top face is at Z = g_height
# Attach the smaller base of the trapezium to the rectangle's top face at Y = -g_width/2

# The trapezium's longer base should be centered along the X axis, matching the block's length
# The profile's bottom left is at (0,0), so to center along X, we shift by -(t_short_base/2 + dx)
trapezium_origin_x = -t_short_base/2 - (t_long_base - t_short_base)/2  # -0.15 - 0.1125 = -0.2625
# But since top left is at x = -dx and top right is at x = t_short_base + dx, the overall span is from -dx to t_short_base + dx = t_long_base

# So, for extrusion, we'll build the profile such that its center along X matches the block's center.

# The bottom (shorter) base goes at Y = -g_width/2, at Z = g_height (top of block)
# We'll extrude along Y (from -g_width/2 to +g_width/2)

# Build the trapezium profile at Y = -g_width/2, Z = g_height, and shift X so it's centered
trapezium_center_x = 0  # Block is centered at X=0
profile_shift_x = - (t_short_base/2 + (t_long_base - t_short_base)/2) + trapezium_center_x  # -0.2625
profile_shift_z = g_height  # Raise to sit on top of block
profile_shift_y = -g_width/2  # At the long edge of the rectangle

# 4. Build the trapezium solid
trapezium = (
    cq.Workplane('YZ')
    .center(profile_shift_x, profile_shift_z)  # shift X and Z
    .polyline(trapezium_pts)
    .close()
    .workplane(offset=profile_shift_y)
    .extrude(g_width)
)

# 5. Combine: The block and the trapezium
result = base.union(trapezium)

# 6. Center the whole assembly in 3D space, if needed (already centered by construction)

# 7. Export as STL
result.val().exportStl("MCTS.stl")