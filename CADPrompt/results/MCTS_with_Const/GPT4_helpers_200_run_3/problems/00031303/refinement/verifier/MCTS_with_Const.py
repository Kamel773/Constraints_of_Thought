import cadquery as cq

# Dimensions
rect_length = 0.75  # vertical (y-axis)
rect_width = 0.75   # horizontal (x-axis)
extrude_height = 0.16071
semi_diameter = 0.75
semi_radius = semi_diameter / 2
hole_diameter = semi_diameter / 4  # 0.1875
hole_radius = hole_diameter / 2

# Start a workplane at the origin
wp = cq.Workplane("XY")

# Sketch the U-shaped profile
# Rectangle sits above, semi-circle at the bottom
profile = (
    wp.moveTo(-rect_width/2, semi_radius)  # bottom left of rectangle
      .lineTo(rect_width/2, semi_radius)   # bottom right of rectangle
      .lineTo(rect_width/2, semi_radius + rect_length)   # top right
      .lineTo(-rect_width/2, semi_radius + rect_length)  # top left
      .lineTo(-rect_width/2, semi_radius)  # back to bottom left
      .threePointArc((0, -semi_radius), (rect_width/2, semi_radius))  # semi-circle under rectangle
      .close()
)

solid = profile.extrude(extrude_height)

# Cut the circular hole at the center of the semi-circle
hole_center = (0, 0)  # center of semi-circle
result = solid.faces("<Z").workplane().center(*hole_center).hole(hole_diameter, extrude_height)

result.val().exportStl("MCTS_with_Const.stl")
