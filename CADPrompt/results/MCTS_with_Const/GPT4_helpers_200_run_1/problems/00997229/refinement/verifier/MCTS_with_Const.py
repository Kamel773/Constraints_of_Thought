import cadquery as cq
import math
# Parameters
rect_length = 0.848067
rect_width = 0.197368
end1_diam = 0.157782  # Smaller end
end2_diam = 0.196626  # Larger end
hole_diam = 0.094737
thickness = 0.04  # Thin wrench
# Center positions for the two ends
center_to_edge = rect_length / 2
end1_center = (-center_to_edge, 0)
end2_center = (center_to_edge, 0)
# Start sketching profile
sk = cq.Workplane("XY")
# Draw left circle (smaller end)
sk = sk.moveTo(*end1_center).circle(end1_diam/2)
# Draw right circle (larger end)
sk = sk.moveTo(*end2_center).circle(end2_diam/2)
# Draw rectangle between the circles
# The rectangle's corners:
# Left: (end1_center[0]+end1_diam/2, -rect_width/2) up to (end1_center[0]+end1_diam/2, rect_width/2)
# Right: (end2_center[0]-end2_diam/2, -rect_width/2) up to (end2_center[0]-end2_diam/2, rect_width/2)
sk = sk.moveTo(end1_center[0]+end1_diam/2, -rect_width/2)
sk = sk.lineTo(end2_center[0]-end2_diam/2, -rect_width/2)
sk = sk.lineTo(end2_center[0]-end2_diam/2, rect_width/2)
sk = sk.lineTo(end1_center[0]+end1_diam/2, rect_width/2)
sk = sk.close()
# Extrude to thickness
solid = sk.extrude(thickness)
# Cut holes at both ends (through ALL)
# The holes must be centered on the two circular ends
result = solid.faces('>Z').workplane(origin=(0,0,0), invert=False)
result = result.pushPoints([end1_center, end2_center]).hole(hole_diam, depth=thickness+0.02)
result.val().exportStl("MCTS_with_Const.stl")
