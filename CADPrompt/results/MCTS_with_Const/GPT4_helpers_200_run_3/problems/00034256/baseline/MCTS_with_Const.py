import cadquery as cq
# Dimensions
base_length = 0.75
base_width = 0.3
wall_thickness = 0.075  # Derived for a reasonable wall
height = 0.45
cap_extra = 0.225  # Cap rectangle extends 0.225 units beyond each side
cap_length = base_length + 2 * cap_extra  # 0.75 + 0.45 = 1.2
cap_thickness = wall_thickness

# Start sketch on XY
wp = cq.Workplane("XY")
# Draw the U profile
# Start at lower left of U
p0 = (-base_length/2, -base_width/2)
p1 = (-base_length/2, base_width/2)
p2 = (-base_length/2 + wall_thickness, base_width/2)
p3 = (-base_length/2 + wall_thickness, -base_width/2 + wall_thickness)
p4 = (base_length/2 - wall_thickness, -base_width/2 + wall_thickness)
p5 = (base_length/2 - wall_thickness, base_width/2)
p6 = (base_length/2, base_width/2)
p7 = (base_length/2, -base_width/2)
# Cap rectangle points
cap_y = base_width/2 + cap_thickness
cap_x1 = -cap_length/2
cap_x2 = cap_length/2
# Build the closed profile: left wall up, inner bottom, right wall up, outer top, left outer, close
profile = [
    p0, p1, p2, p3, p4, p5, p6, p7, p0,  # U perimeter (loop)
    (cap_x2, cap_y), (cap_x1, cap_y), (cap_x1, base_width/2), (cap_x2, base_width/2), (cap_x2, cap_y) # Cap rectangle
]
# Use polyline to create the closed wire, then close
sketch = (
    wp.moveTo(p0[0], p0[1])
      .lineTo(p1[0], p1[1])
      .lineTo(p2[0], p2[1])
      .lineTo(p3[0], p3[1])
      .lineTo(p4[0], p4[1])
      .lineTo(p5[0], p5[1])
      .lineTo(p6[0], p6[1])
      .lineTo(p7[0], p7[1])
      .lineTo(p0[0], p0[1])
      .lineTo(cap_x2, base_width/2)
      .lineTo(cap_x2, cap_y)
      .lineTo(cap_x1, cap_y)
      .lineTo(cap_x1, base_width/2)
      .close()
)
result = sketch.extrude(height)
result.val().exportStl("MCTS_with_Const.stl")