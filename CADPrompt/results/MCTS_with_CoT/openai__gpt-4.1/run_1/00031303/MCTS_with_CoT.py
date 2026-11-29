import cadquery as cq

# Parameters
rect_length = 0.75
rect_width = 0.75
semi_diameter = 0.75
semi_radius = semi_diameter / 2
extrude_height = 0.16071
cutout_diameter = semi_diameter / 4
cutout_radius = cutout_diameter / 2

# Start sketch on XY plane
wp = cq.Workplane('XY')

# Rectangle: Place so that its bottom edge is at y=0
# The rectangle will span from y=0 to y=rect_length and from x=-rect_width/2 to x=rect_width/2
wp = wp.moveTo(-rect_width/2, 0).rect(rect_width, rect_length, centered=False)

# Add semi-circle at the bottom edge (centered on x=0, y=0), counter-clockwise from left to right
wp = wp.moveTo(-semi_radius, 0).threePointArc((0, -semi_radius), (semi_radius, 0)).close()

# Extrude the U-shaped profile
solid = wp.extrude(extrude_height)

# Cut circular hole at center of semi-circle, through all
cut_center = (0, -semi_radius)
solid = solid.faces('>Z').workplane(centerOption='CenterOfMass').center(*cut_center).hole(cutout_diameter, extrude_height)

solid.val().exportStl("MCTS_with_CoT.stl")