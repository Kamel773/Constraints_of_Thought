import cadquery as cq
# Dimensions
length = 0.25
width = 0.75
base_height = 0.02
cyl_diameter = 0.07
cyl_radius = cyl_diameter / 2
cyl_height = 0.04
# Create base rectangle
result = cq.Workplane('XY').box(length, width, base_height)
# Calculate circle centers (placed on the short end, centered width-wise, side by side touching)
cyl_center_x = -length/2 + cyl_radius
spacing = cyl_diameter  # Touching, so centers are separated by the diameter
first_cyl_y = -cyl_radius/2
second_cyl_y = cyl_radius/2 + cyl_diameter
center1 = (cyl_center_x, -cyl_diameter/2)
center2 = (cyl_center_x, cyl_diameter/2)
# Add two cylinders on one end
result = (
    result.faces('>Z')
    .workplane()
    .moveTo(center1[0], center1[1])
    .circle(cyl_radius)
    .moveTo(center2[0] - center1[0], center2[1] - center1[1])
    .circle(cyl_radius)
    .extrude(cyl_height)
)
result.val().exportStl("MCTS_with_Const.stl")