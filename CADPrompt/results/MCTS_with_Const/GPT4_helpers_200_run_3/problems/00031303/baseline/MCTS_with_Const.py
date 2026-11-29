import cadquery as cq

# Dimensions
rect_length = 0.75  # vertical (y-axis)
rect_width = 0.75   # horizontal (x-axis)
extrude_height = 0.16071
semi_diameter = 0.75
semi_radius = semi_diameter / 2
hole_diameter = semi_diameter / 4  # 0.267857
hole_radius = hole_diameter / 2

# Sketch the U-shaped profile
wp = cq.Workplane("XY")
# Start at the bottom left of the rectangle (rectangle sits above semi-circle)
profile = (
    wp.moveTo(-rect_width/2, semi_radius)  # bottom left of rectangle
      .lineTo(rect_width/2, semi_radius)   # bottom right of rectangle
      .lineTo(rect_width/2, semi_radius + rect_length)   # top right
      .lineTo(-rect_width/2, semi_radius + rect_length)  # top left
      .lineTo(-rect_width/2, semi_radius)  # back to bottom left
      .threePointArc((0, -semi_radius), (rect_width/2, semi_radius))  # semi-circle under rectangle
)
solid = profile.close().extrude(extrude_height)

# Cut the circular hole at the center of the semi-circle
hole_center = (0, 0)  # center of semi-circle is at (0,0)
result = solid.faces("<Z").workplane(centerOption="CenterOfMass").center(*hole_center).hole(hole_diameter, extrude_height)

result.val().exportStl("MCTS_with_Const.stl")