import cadquery as cq

# Dimensions
rect_width = 0.75
rect_length = 0.75
semi_diameter = 0.75
semi_radius = semi_diameter / 2
extrude_height = 0.16071
cutout_diameter = semi_diameter / 4
cutout_radius = cutout_diameter / 2

# Sketch rectangle: lower left at (0,0), upper right at (rect_width, rect_length)
# Place semi-circle centered at bottom edge
wp = cq.Workplane("XY")
# Draw rectangle
outline = wp.rect(rect_width, rect_length)
# Draw semi-circle centered at bottom of rectangle
outline = outline.moveTo(0, -rect_length/2).radiusArc((0, rect_length/2), semi_radius)
outline = outline.close()
# Extrude the U-shaped outline
solid = outline.extrude(extrude_height)

# Cutout: center at bottom center of the tag (i.e., at y = -rect_length/2, x = 0)
cutout_center_y = -rect_length/2
cutout_center_x = 0
solid = solid.faces("<Z").workplane(centerOption="CenterOfMass").center(cutout_center_x, cutout_center_y).hole(cutout_diameter, depth=extrude_height)

solid.val().exportStl("MCTS_with_CoT.stl")