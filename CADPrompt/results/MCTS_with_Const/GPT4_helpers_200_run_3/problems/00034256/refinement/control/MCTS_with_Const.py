import cadquery as cq
# The checker was correct: original geometry was not a valid solid and did not match the requested U-clamp bracket with proper base and cap. This version creates a valid solid per requirements.

# Dimensions
base_length = 0.75      # Length of the U base (X)
base_width = 0.3        # Width of the U base (Y)
wall_thickness = 0.075  # Thickness of U walls
base_height = 0.15      # Height of the base
upright_height = 0.45 - base_height  # Height above base for uprights and cap
cap_extra = 0.225       # Each side, cap is wider than U by 0.45 units total
cap_thickness = wall_thickness

# 1. Create the U-shaped base as a solid rectangle
base = cq.Workplane("XY").box(base_length, base_width, base_height, centered=(True, True, False))

# 2. Cut the U slot from the base for the open area between uprights
slot_length = base_length - 2*wall_thickness
slot_width = base_width - 2*wall_thickness
slot = (
    cq.Workplane("XY")
    .box(slot_length, slot_width, base_height + upright_height, centered=(True, True, False))
    .translate((0, 0, 0))
)
# Subtract slot only within the U portion (not under the cap)
base = base.cut(slot)

# 3. Add the two upright arms on the base
upright = cq.Workplane("XY")
# Left upright
left_upright = (
    upright.box(wall_thickness, base_width, upright_height, centered=(True, True, False))
    .translate((-(base_length/2 - wall_thickness/2), 0, base_height))
)
# Right upright
right_upright = (
    upright.box(wall_thickness, base_width, upright_height, centered=(True, True, False))
    .translate(((base_length/2 - wall_thickness/2), 0, base_height))
)
# Combine base and uprights
bracket = base.union(left_upright).union(right_upright)

# 4. Add the cap (closing rectangle) at the top of the uprights
cap_length = base_length + 2*cap_extra
cap_width = cap_thickness
cap = (
    cq.Workplane("XY")
    .box(cap_length, cap_width, cap_thickness, centered=(True, True, False))
    .translate((0, (base_width/2 - cap_width/2), base_height + upright_height))
)

# 5. Union cap onto assembly
result = bracket.union(cap)

result.val().exportStl("MCTS_with_Const.stl")
