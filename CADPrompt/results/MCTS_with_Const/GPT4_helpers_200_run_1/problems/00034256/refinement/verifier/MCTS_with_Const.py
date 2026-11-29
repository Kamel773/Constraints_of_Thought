import cadquery as cq
# Parameter definitions
base_length = 0.75  # length of U base (X direction)
base_width = 0.3    # width of U (Y direction)
base_height = 0.15  # thickness of U base (Z direction)
wall_thickness = 0.1  # thickness of U walls
cap_extra_width = 0.45  # how much wider the cap is than the U
cap_width = base_width + cap_extra_width  # total width of cap
cap_height = 0.3  # extrusion height for cap
cap_length = wall_thickness  # thickness of cap in Y (matches wall thickness)
total_height = base_height + cap_height  # total height after cap is added
# 1. Create the U-shaped body (as a solid block)
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)
# 2. Cut the interior of the U (leave wall_thickness on sides and back, open at front)
# U opens in +Y direction
inner_length = base_length - 2 * wall_thickness
inner_width = base_width - wall_thickness  # open at +Y, so cut starts at (0, 0)
# Move to top face, position the internal cutout so it leaves wall at -Y, open at +Y
cutout_origin_y = -base_width/2 + wall_thickness  # so back wall remains
result = (
    result.faces(">Z").workplane()
    .center(0, cutout_origin_y)
    .rect(inner_length, inner_width, centered=True)
    .cutBlind(-base_height)
)
# 3. Add the cap (rectangle wider than U by cap_extra_width)
# Cap sits on top of base, closing the open (+Y) side of the U
# Position: center X=0, Y at front face + half cap_length
cap_center_y = base_width/2 + cap_length/2
result = (
    result.faces(">Z").workplane()
    .center(0, cap_center_y)
    .rect(base_length, cap_width, centered=True)
    .extrude(cap_height)
)
result.val().exportStl("MCTS_with_Const.stl")
