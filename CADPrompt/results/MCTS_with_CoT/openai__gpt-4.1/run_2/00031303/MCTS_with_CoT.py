import cadquery as cq
rect_length = 0.75
rect_width = 0.75
semi_diameter = 0.75
extrude_height = 0.16071
cutout_diameter = semi_diameter / 4
wp = cq.Workplane('XY')
# Draw rectangle with bottom at y = -rect_width/2
rect = wp.rect(rect_length, rect_width)
# Create semi-circle at bottom center
center_x = 0
center_y = -rect_width / 2
sk = rect.moveTo(center_x - semi_diameter / 2, center_y).threePointArc((center_x, center_y - semi_diameter / 2), (center_x + semi_diameter / 2, center_y)).hLineTo(center_x - rect_length / 2).vLineTo(rect_width).hLineTo(rect_length).vLineTo(-rect_width).close()
solid = sk.extrude(extrude_height)
# Drill hole at center of rounded part
hole_y = center_y - semi_diameter / 2
solid = solid.faces('>Z').workplane(centerOption="CenterOfMass").center(0, hole_y).hole(cutout_diameter, depth=extrude_height)
solid.val().exportStl("MCTS_with_CoT.stl")