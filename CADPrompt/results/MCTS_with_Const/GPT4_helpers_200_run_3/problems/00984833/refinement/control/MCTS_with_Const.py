import cadquery as cq
# The checker says fewer than two planar +Z levels; check original request.
# The request is: base rectangle (length, width_base) extruded to height; then a second rectangle (same length, width_upper) centered, extruded by the same height, so total height is 2*height with a step between.
# The original code used width_base < width_upper, which is impossible, but per request, width_upper = 0.198188 > width_base = 0.049547, so the upper tier is WIDER than the base. This seems odd, but follow the numbers as requested.
# Build base
length = 0.475652
width_base = 0.049547
width_upper = 0.198188
height = 0.317101
# Base
result = cq.Workplane("XY").rect(length, width_base).extrude(height)
# Upper tier: centered, same length, width_upper, extrude same height
result = result.faces("+Z").workplane().rect(length, width_upper).extrude(height)
# Export
result.val().exportStl("MCTS_with_Const.stl")
