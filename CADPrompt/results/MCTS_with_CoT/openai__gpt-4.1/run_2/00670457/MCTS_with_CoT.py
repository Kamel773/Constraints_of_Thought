import cadquery as cq

# Dimensions
rect_length = 0.051687  # Shorter edge (X direction)
rect_width = 0.120604   # Longer edge (Y direction)
extrude_height = 0.75

# Trapezium dimensions
trap_base = rect_length  # Attach to rectangle's short edge
trap_top = 0.025        # Arbitrary, less than base to form isosceles trapezium
trap_height = 0.03      # Arbitrary height for the trapezium

# Rectangle profile (centered at origin for clarity)
wp = cq.Workplane("XY")
rect = wp.rect(rect_length, rect_width)

# The rectangle is centered; let's place the base of the trapezium at the top short edge (Y = +rect_width/2)
# Trapezium base spans from (-(base/2), rect_width/2) to (+(base/2), rect_width/2)
# Trapezium top spans from (-(trap_top/2), rect_width/2 + trap_height) to (+(trap_top/2), rect_width/2 + trap_height)
trap_p1 = (-trap_base/2, rect_width/2)
trap_p2 = (trap_base/2, rect_width/2)
trap_p3 = (trap_top/2, rect_width/2 + trap_height)
trap_p4 = (-trap_top/2, rect_width/2 + trap_height)

# Combine both profiles in the same sketch
profile = (
    wp.moveTo(-rect_length/2, -rect_width/2)
      .lineTo(rect_length/2, -rect_width/2)
      .lineTo(rect_length/2, rect_width/2)
      .lineTo(-rect_length/2, rect_width/2)
      .close()
      # Trapezium
      .moveTo(*trap_p1)
      .lineTo(*trap_p2)
      .lineTo(*trap_p3)
      .lineTo(*trap_p4)
      .close()
)

# Extrude
result = profile.extrude(extrude_height)

result.val().exportStl("MCTS_with_CoT.stl")