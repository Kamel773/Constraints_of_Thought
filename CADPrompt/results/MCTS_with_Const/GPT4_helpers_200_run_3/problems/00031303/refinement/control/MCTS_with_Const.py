import cadquery as cq

# Dimensions
rect_length = 0.75  # vertical (y-axis)
rect_width = 0.75   # horizontal (x-axis)
extrude_height = 0.16071
semi_diameter = 0.75
semi_radius = semi_diameter / 2
hole_diameter = semi_diameter / 4  # 0.267857
hole_radius = hole_diameter / 2

# Build profile: rectangle on top, semi-circle at bottom
# The center of the semi-circle is (0, 0)
# Rectangle sits just above the semi-circle, touching at y=semi_radius
profile = (
    cq.Workplane("XY")
    .moveTo(-rect_width/2, semi_radius)    # bottom left of rectangle
    .lineTo(rect_width/2, semi_radius)     # bottom right of rectangle
    .lineTo(rect_width/2, semi_radius + rect_length) # top right
    .lineTo(-rect_width/2, semi_radius + rect_length) # top left
    .close()
    .moveTo(semi_radius, 0)                # start of semi-circle (rightmost point)
    .radiusArc((-semi_radius, 0), semi_radius) # bottom semi-circle to leftmost point
    .close()
)
solid = profile.extrude(extrude_height)

# Cut the through hole at the exact center of the semi-circle (0,0)
result = solid.faces('>Z').workplane(origin=(0,0,0)).center(0, 0).hole(hole_diameter, extrude_height)

result.val().exportStl("MCTS_with_Const.stl")
