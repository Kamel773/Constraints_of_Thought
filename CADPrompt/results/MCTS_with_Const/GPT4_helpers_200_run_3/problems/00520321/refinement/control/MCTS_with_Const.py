import cadquery as cq
# The checker claims each cylinder has a height of 0.070431, though code requests 0.140625. The likely cause is that extrusion direction or workplane offset was halving the intended height. We will ensure correct placement and height.
# Dimensions
length = 1.23418
width = 0.617188
height = 0.75
cyl_diameter = 0.380469
cyl_height = 0.140625
padding = 0.118359
# Prism base
result = cq.Workplane('XY').box(length, width, height)
# Cylinder X positions (centered on length, padded from ends)
cyl_x1 = -0.5 * length + padding + 0.5 * cyl_diameter
cyl_x2 =  0.5 * length - padding - 0.5 * cyl_diameter
cyl_y = 0 # centered along width
# Cylinders are attached at the bottom, hanging below
# The bottom face of the prism is at z = -0.5 * height
# The cylinder should extend from z = -0.5 * height downwards (minus), so base at z = -0.5*height, tip at z = -0.5*height - cyl_height
# First cylinder
cyl1 = (
    cq.Workplane('XY')
    .center(cyl_x1, cyl_y)
    .workplane(offset=-0.5*height)
    .circle(0.5 * cyl_diameter)
    .extrude(-cyl_height) # extrude downward so total height is correct
)
# Second cylinder
cyl2 = (
    cq.Workplane('XY')
    .center(cyl_x2, cyl_y)
    .workplane(offset=-0.5*height)
    .circle(0.5 * cyl_diameter)
    .extrude(-cyl_height)
)
# Combine
result = result.union(cyl1).union(cyl2)
result.val().exportStl("MCTS_with_Const.stl")
