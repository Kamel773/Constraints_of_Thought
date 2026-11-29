import cadquery as cq

# Parameters
base_length = 0.75  # Length of the U base (X direction)
outer_width = 0.3   # Outer width of the U (Y direction)
wall_thickness = 0.1  # Thickness of U walls
base_height = 0.15  # Height of the base (Z direction)
leg_height = 0.45   # Total height of bracket (Z direction)
cap_extra_width = 0.45  # Extra width of the closing rectangle over the U's width

# 1. Sketch U-shape on XY, centered at (0,0)
# First make the outer profile
outer = cq.Workplane("XY").rect(base_length, outer_width)
# Subtract slot from outer to form U profile
slot_length = base_length - 2*wall_thickness
slot_width = outer_width - 2*wall_thickness
# Move the slot DOWN so base is left, not up
# The slot should be centered but pushed DOWN by base_height/2, so the slot starts above the bottom wall
slot = cq.Workplane("XY").center(0, -((outer_width-slot_width)/2)).rect(slot_length, slot_width)
# Cutting works only for solids, so extrude 2D sketches first, then cut
outer_3d = outer.extrude(base_height)
slot_3d = slot.extrude(base_height)
# Subtract the slot solid from the outer solid
base = outer_3d.cut(slot_3d)

# 2. Sketch rectangle to close the open part of U and extrude it upward to form 'clamping' part
cap_width = outer_width + cap_extra_width
cap_length = wall_thickness
cap_x = (base_length/2) - (cap_length/2)
cap_y = 0
cap = (
    cq.Workplane("XY")
    .center(cap_x, cap_y)
    .rect(cap_length, cap_width)
    .extrude(leg_height - base_height)
    .translate((0, 0, base_height))
)

# 3. Combine base and cap to complete the U-shaped clamping bracket
bracket = base.union(cap)

# Export
bracket.val().exportStl("MCTS.stl")