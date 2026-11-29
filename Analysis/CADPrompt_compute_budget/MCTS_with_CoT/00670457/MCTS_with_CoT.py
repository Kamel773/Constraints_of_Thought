import cadquery as cq
# Rectangle parameters
rect_length = 0.051687  # Shorter edge, will be along X
rect_width = 0.120604   # Longer edge, will be along Y
extrude_height = 0.75
# Trapezium parameters
trap_base = rect_length  # same as rectangle short edge
trap_top = 0.025         # arbitrary shorter top base (>0 and < trap_base)
trap_height = 0.04       # reasonable trapezium height
# Create rectangle on XY plane, bottom left at (0,0)
wp = cq.Workplane("XY")
rect = wp.moveTo(0, 0).rect(rect_length, rect_width, centered=False)
# Coordinates for base of rectangle
base_x0, base_y0 = 0, 0
base_x1, base_y1 = rect_length, 0
# Trapezium points: base aligns with rectangle's bottom edge
trap_p0 = (base_x0, base_y0)
trap_p1 = (base_x1, base_y1)
delta = (trap_base - trap_top) / 2
trap_p2 = (base_x1 - delta, base_y1 - trap_height)
trap_p3 = (base_x0 + delta, base_y0 - trap_height)
# Combine rectangle and trapezium into a single profile
profile = (
    wp.moveTo(0, 0)
      .lineTo(rect_length, 0)
      .lineTo(rect_length, rect_width)
      .lineTo(0, rect_width)
      .close()
      .moveTo(trap_p0[0], trap_p0[1])
      .lineTo(trap_p1[0], trap_p1[1])
      .lineTo(trap_p2[0], trap_p2[1])
      .lineTo(trap_p3[0], trap_p3[1])
      .close()
)
# Extrude the combined profile
result = profile.extrude(extrude_height)
result.val().exportStl("MCTS_with_CoT.stl")