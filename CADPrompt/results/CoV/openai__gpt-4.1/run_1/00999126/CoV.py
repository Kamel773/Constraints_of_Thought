import cadquery as cq

length = 1.48234
width = 0.413495
height = 0.039009
rc_length = 0.147465
rc_width = 0.183609
rc_offset = 0.115044
lc_length = 0.320737
lc_width = 0.187173
lc_offset = 0.101171

# Create base rectangle
base = cq.Workplane('XY').rect(length, width).extrude(height)

# Define cutout centers
right_cut_center_x = length / 2 - rc_offset - rc_length / 2
left_cut_center_x = -length / 2 + lc_offset + lc_length / 2

cuts = [
    (right_cut_center_x, 0, rc_length, rc_width),
    (left_cut_center_x, 0, lc_length, lc_width)
]

# Cut rectangular holes in the base
for cx, cy, clen, cwid in cuts:
    cut_profile = cq.Workplane('XY').center(cx, cy).rect(clen, cwid).extrude(height + 1e-3)
    base = base.cut(cut_profile)

# Translate as specified
result = base.translate((0.008832, 0, 0.5 * height))

# Export result
result.val().exportStl('CoV.stl')