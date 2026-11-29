import cadquery as cq
import math

# Dimensions for each 'page' (rectangle)
rect_length = 0.46077  # along the 'book spine'
rect_width = 0.75      # depth from spine to edge
rect_height = 0.048077 # thickness
open_angle_deg = 140   # total open angle of the book

# The two rectangles meet at the 'spine' edge, aligned along the Y axis at X=0, Z=0
# We'll make each rectangle (page) with its long edge along Y, thickness along Z, and joined at X=0

# The hinge (spine) line is along Y at X=0
half_angle_deg = open_angle_deg / 2

# Left page: rotated -half_angle about Z axis around the spine
left_page = (
    cq.Workplane("XY")
    .moveTo(0, 0) # spine at (0,0)
    .rect(rect_length, rect_width)
    .extrude(rect_height)
    .translate((0, 0, 0))
    .rotate((0, 0, 0), (0, 0, 1), -half_angle_deg)
)

# Right page: rotated +half_angle about Z axis around the spine
right_page = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .rect(rect_length, rect_width)
    .extrude(rect_height)
    .translate((0, 0, 0))
    .rotate((0, 0, 0), (0, 0, 1), half_angle_deg)
)

# Shift both pages so their long edge (spine) coincides at X=0 (center of book)
# By default, CQ rectangles are centered; so the spine is at X=-(rect_length/2)
# We need to shift each by +rect_length/2 in X so one edge lies at X=0
left_page = left_page.translate((rect_length/2, 0, 0))
right_page = right_page.translate((rect_length/2, 0, 0))

# Union left and right pages
result = left_page.union(right_page)

result.val().exportStl("MCTS_with_Const.stl")
