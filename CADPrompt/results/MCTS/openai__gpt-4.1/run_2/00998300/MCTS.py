import cadquery as cq

# Dimensions (all in meters)
vertical_length = 0.036
vertical_width = 0.0135
vertical_height = 0.9

horizontal_length = 0.24
horizontal_width = 0.0135
horizontal_extrude = vertical_length  # 0.036

# Position for the horizontal bar
horizontal_bar_offset_from_top = 0.15  # Distance from top of vertical bar to bottom of horizontal bar
horizontal_bar_bottom_z = vertical_height - horizontal_bar_offset_from_top
horizontal_bar_center_z = horizontal_bar_bottom_z + (horizontal_extrude / 2)

# 1. Create the vertical rectangle and extrude
vertical = (
    cq.Workplane("XY")
    .rect(vertical_length, vertical_width)
    .extrude(vertical_height)
)

# 2. Create the horizontal rectangle and extrude it into a bar
#    Position it so its bottom face is 0.15m below the top of the vertical bar
#    and centered in width and thickness
horizontal = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(horizontal_length, horizontal_width)
    .workplane(offset=horizontal_bar_center_z)
    .extrude(horizontal_extrude)
)

# 3. Move the horizontal bar to align it with the vertical bar
# The vertical bar is extruded from z=0 to z=vertical_height
# The horizontal bar is extruded in +z from its sketch plane at horizontal_bar_center_z,
# so we need to orient it so it sticks out from the front of the vertical bar, centered in y.
# To do this, we translate it by vertical_length/2 in x, so the vertical bar and horizontal bar are flush at the back.
horizontal = horizontal.translate((vertical_length/2 + horizontal_extrude/2, 0, 0))

# 4. Combine the two solids
result = vertical.union(horizontal)

# 5. Export to STL
result.val().exportStl("MCTS.stl")