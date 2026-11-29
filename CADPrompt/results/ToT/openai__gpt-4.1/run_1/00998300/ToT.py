import cadquery as cq

# Parameters
vertical_length = 0.9          # Height of the vertical bar
vertical_width = 0.0135        # Width of the vertical bar
vertical_depth = 0.036         # Depth (extrude amount) of the vertical bar
horizontal_length = 0.24       # Length of the T crossbar
horizontal_width = 0.0135      # Width (same as vertical bar)
horizontal_depth = 0.036       # Depth (extrude amount, same as vertical bar)
horizontal_offset_from_top = 0.15  # Distance from top to T crossbar center

# 1. Create the vertical bar (standing on XY, extruded in Z)
vertical = (
    cq.Workplane("XY")
    .rect(vertical_width, vertical_depth)
    .extrude(vertical_length)
)

# 2. Create the horizontal bar (T crossbar)
# Place the crossbar so its center is at (vertical_length - horizontal_offset_from_top) in Z
horizontal_z = vertical_length - horizontal_offset_from_top
horizontal = (
    cq.Workplane("XY")
    .rect(horizontal_length, horizontal_depth)
    .extrude(horizontal_width)
    .translate((0, 0, horizontal_z))
    .translate((0, (vertical_depth - horizontal_depth)/2, 0)) # align depths
)

# 3. Union both parts to create the T shape
T_shape = vertical.union(horizontal)

# Export to STL
T_shape.val().exportStl("ToT.stl")