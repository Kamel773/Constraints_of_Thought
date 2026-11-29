import cadquery as cq
# Dimensions
base_length = 0.75
base_width = 0.3
base_height = 0.15
wall_thickness = 0.1
cap_extra_width = 0.45
cap_width = base_width + cap_extra_width
cap_length = wall_thickness
cap_height = 0.3
total_height = base_height + cap_height
# Outer U base rectangle
outer = cq.Workplane("XY").rect(base_length, base_width)
# Inner cutout for U (open along +Y)
inner_length = base_length - 2*wall_thickness
inner_width = base_width - wall_thickness
# Cutout starts flush with -base_width/2+wall_thickness/2, ends before +base_width/2 (so U is open on +Y)
# So, cutout is positioned to leave the 'open' at +Y
cutout_y_shift = (base_width - wall_thickness)/2 - wall_thickness/2
cutout = (
    cq.Workplane("XY")
    .center(0, -cutout_y_shift)
    .rect(inner_length, inner_width)
)
# Build base solid and cut
w = outer.extrude(base_height)
w = w.cut(cutout.extrude(base_height))
# Add the cap: rectangle wider than U, closes open (+Y) end, sits atop base
cap_center_y = base_width/2 + cap_length/2
cap = (
    cq.Workplane("XY")
    .center(0, cap_center_y)
    .rect(base_length, cap_width)
    .extrude(cap_height)
)
# Move cap up to sit on base
cap = cap.translate((0, 0, base_height))
result = w.union(cap)
result.val().exportStl("MCTS_with_Const.stl")
