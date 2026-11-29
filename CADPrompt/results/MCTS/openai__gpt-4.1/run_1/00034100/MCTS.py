import cadquery as cq

# Dimensions
length = 0.47368
width = 0.31579
height = 0.75
hole_diameter = 0.196206
hole_radius = hole_diameter / 2
hole_offset_below_top = 0.146132
slit_width = 0.007895
slit_depth = 0.196132

# 1. Create base block
block = (
    cq.Workplane('XY')
    .box(length, width, height, centered=(True, True, False))
)

# 2. Cut cylindrical hole, positioned at center, with top of hole offset below top surface
hole_center_z = height - hole_offset_below_top  # Z coordinate of circle center
hole_extrude_depth = height  # Ensure it cuts all the way through
block = (
    block.faces('>Z').workplane(origin=(0, 0, -hole_offset_below_top))
    .hole(hole_diameter, depth=height - hole_offset_below_top, clean=True)
)

# 3. Cut the slit from top of hole to nearest short edge
# The short edge is along width (0.31579), so slit runs along Y
y_slit_extent = width / 2 - hole_radius  # Distance from center to short edge minus hole radius

# The slit rectangle starts at the tangent point of the hole and extends to the edge
# We'll draw the slit rectangle so its long axis is along Y, width is slit_width along X
slit_length = y_slit_extent  # From hole edge to block edge
# (We'll also slightly extend the slit so it fully cuts through to the edge)
slit_extra = 0.02  # Extra offset to ensure cut reaches the edge

# Slit rectangle center position:
# X = 0 (centered)
# Y = (hole_radius + (y_slit_extent + slit_extra)/2)
# Z = top surface (height)
slit_rect_center_y = hole_radius + (slit_length + slit_extra) / 2

block = (
    block.faces('>Z').workplane(centerOption='CenterOfMass')
    .center(0, slit_rect_center_y)
    .rect(slit_width, slit_length + slit_extra)
    .cutBlind(-slit_depth)
)

# Export to STL
block.val().exportStl("MCTS.stl")