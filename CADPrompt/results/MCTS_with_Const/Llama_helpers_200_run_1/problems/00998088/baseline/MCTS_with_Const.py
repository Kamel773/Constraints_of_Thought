import cadquery as cq
from cadquery import exporters

# Create a sketch of a long rectangle with dimensions 1.5 units in length and 0.413793 units in width
rect = cq.Workplane("XY").rect(1.5, 0.413793)

# Extrude the sketch of the long rectangle by 0.031034 units in height to create the base of the rectangular 3D object
base = rect.extrude(0.031034)

# Draw two sketches of small rectangles with dimensions calculated as length - 1.28276 divided by 2 for length and width - 0.31034 for width
small_rect_length = (1.5 - 1.28276) / 2
small_rect_width = 0.413793 - 0.31034
small_rect = cq.Workplane("XY").rect(small_rect_length, small_rect_width)

# Round the edges of these rectangles at two corners corresponding to the longer edge of the rectangle with a fillet radius of 0.025 units
# The fillet method can only be used on solids, so we need to extrude the rectangles first
small_rect_extruded = small_rect.extrude(0.031034)
small_rect_fillet = small_rect_extruded.fillet(0.025)

# Negatively extrude these rectangle sketches to create two square-shaped cutouts with rounded edges at two corners of the rectangular plate
cutout1 = small_rect_fillet.translate([0.5 - small_rect_length / 2, 0.413793 / 2 - small_rect_width / 2, 0])
cutout2 = small_rect_fillet.translate([0.5 - small_rect_length / 2 + small_rect_length + 0.28276, 0.413793 / 2 - small_rect_width / 2, 0])

# Ensure these cutouts are symmetrically placed and aligned with the edges of the main rectangle
result = base.cut(cutout1).cut(cutout2)
result.val().exportStl("MCTS_with_Const.stl")