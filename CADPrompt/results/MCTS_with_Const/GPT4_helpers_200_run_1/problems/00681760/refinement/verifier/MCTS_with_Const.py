import cadquery as cq

# Dimensions
length = 0.525      # Rectangle length (X)
width = 0.75        # Rectangle width (Y)
rect_height = 0.1125  # Rectangle height (Z)
trap_long_base = length      # Trapezium longer base (top, X)
trap_short_base = 0.3        # Trapezium shorter base (bottom, X)
trap_height = rect_height    # Trapezium height (Z)

# 1. Create base rectangle (block)
base = cq.Workplane('XY').box(length, width, rect_height)

# 2. Create inverted trapezoidal prism for the tier
# The trapezium profile is in the XZ plane, extruded along Y (width direction)
# Attach the smaller base flush to the rectangle's top surface, along one long (X) edge

# Rectangle's top surface is at Z = +rect_height/2
# Place the trapezium so that its bottom (short base) lies in the XZ plane at Z = +rect_height/2,
# with its short base centered along the rectangle's X (length) axis, and its Y center matching the base
# The longer base of the trapezium is at height Z = +rect_height/2 + trap_height

# Trapezium vertices in local XZ (extrude along Y):
# - bottom left:  -trap_short_base/2, 0
# - bottom right: +trap_short_base/2, 0
# - top right:    +trap_long_base/2,  trap_height
# - top left:     -trap_long_base/2,  trap_height
# This profile will be extruded along Y by 'width'

trapezium_profile = [
    (-trap_short_base/2, 0),
    (trap_short_base/2, 0),
    (trap_long_base/2, trap_height),
    (-trap_long_base/2, trap_height),
]

# Create trapezium profile on XZ plane, at origin
trapezium = (
    cq.Workplane('XZ')
    .polyline(trapezium_profile)
    .close()
    .extrude(width)
)

# Now position the trapezoidal prism:
# - Move it so that its bottom face is at Z=+rect_height/2 (top of base)
# - Its short base is centered along X (matches the rectangle's X center)
# - Its Y is centered on the base (both are centered at Y=0)
trapezium = trapezium.translate((0, 0, rect_height/2))

# 3. Combine both solids
tiered = base.union(trapezium)

result = tiered
result.val().exportStl("MCTS_with_Const.stl")
