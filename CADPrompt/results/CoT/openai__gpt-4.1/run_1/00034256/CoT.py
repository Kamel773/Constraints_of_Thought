import cadquery as cq

# Base U dimensions
base_length = 0.75  # X direction
u_width = 0.3       # Y direction
wall_thickness = 0.1
base_thickness = 0.15
vertical_height = 0.45

# The closing rectangle is wider than the U by 0.45 units
close_extra = 0.45
close_width = u_width + close_extra  # Total closing rectangle width
close_thickness = wall_thickness     # Same as wall thickness

# Start with the base plate
result = cq.Workplane("XY").box(base_length, u_width, base_thickness, centered=(True, True, False))

# Left vertical wall
result = result.union(
    cq.Workplane("XY")
    .transformed(offset=(-base_length/2 + wall_thickness/2, 0, base_thickness))
    .box(wall_thickness, u_width, vertical_height, centered=(True, True, False))
)

# Right vertical wall
result = result.union(
    cq.Workplane("XY")
    .transformed(offset=(base_length/2 - wall_thickness/2, 0, base_thickness))
    .box(wall_thickness, u_width, vertical_height, centered=(True, True, False))
)

# Closing rectangle on top (open part of U)
result = result.union(
    cq.Workplane("XY")
    .transformed(offset=(0, 0, base_thickness + vertical_height - close_thickness))
    .box(close_thickness, close_width, close_thickness, centered=(False, True, False))
    .translate((base_length/2 - close_thickness, 0, 0))
)

# Export as STL
result.val().exportStl("CoT.stl")