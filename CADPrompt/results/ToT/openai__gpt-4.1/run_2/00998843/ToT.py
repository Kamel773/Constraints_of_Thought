import cadquery as cq

# Dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15

top_length = 0.5
# Placed at one end (centered in length, offset in width)
top_width = 0.35
top_height = 0.15

hole_diameter = 0.2

# Calculate offsets for alignment
# The top block is positioned at one end, so its center along width is offset
width_offset = (base_width - top_width) / 2  # offset from base center to top center in Y

# Start by making the base at (0,0,0)
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Add the top block on one end (aligned at one side in Y, centered in X)
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(0, -width_offset, 0))
    .rect(top_length, top_width)
    .extrude(top_height)
)

# Position of the center of the top block (for hole placement)
top_center_z = base_height + top_height / 2

def get_center(obj):
    # Get the combined bounding box center (X, Y, Z)
    bb = obj.val().BoundingBox()
    center = (
        (bb.xmin + bb.xmax) / 2,
        (bb.ymin + bb.ymax) / 2,
        (bb.zmin + bb.zmax) / 2
    )
    return center

# Find the geometric center and move model so its center is at the origin
center = get_center(result)
result = result.translate((-center[0], -center[1], -center[2]))

# After translation, top block's center is at:
hole_z = base_height + top_height/2 - center[2]
hole_y = -width_offset - center[1]
# X is at center (0)

# Drill the hole through both blocks
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, hole_y)
    .hole(hole_diameter, base_height + top_height)
)

# Export as STL
result.val().exportStl("ToT.stl")