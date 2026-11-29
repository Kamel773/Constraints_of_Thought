import cadquery as cq

# Parameters
length = 0.848067
rect_width = 0.197368
circle1_d = 0.157782  # Smaller circle
circle2_d = 0.196626  # Larger circle
hole_d = 0.094737
thickness = 0.025  # Thickness of the wrench

# Calculate positions for the circles (centered at ends of the rectangle)
half_length = length / 2

# Start a new workplane
result = (
    cq.Workplane("XY")
      # Draw smaller circle on the left
      .moveTo(-half_length, 0)
      .circle(circle1_d / 2)
      # Draw rectangle connecting two circles
      .moveTo(-half_length + circle1_d/2, rect_width/2)
      .lineTo(half_length - circle2_d/2, rect_width/2)
      .lineTo(half_length - circle2_d/2, -rect_width/2)
      .lineTo(-half_length + circle1_d/2, -rect_width/2)
      .close()
      # Draw larger circle on the right
      .moveTo(half_length, 0)
      .circle(circle2_d / 2)
      .extrude(thickness)
)

# Cut holes on both ends
offset1 = -half_length
offset2 = half_length
result = (
    result.faces("<Z").workplane()
      .pushPoints([(offset1, 0), (offset2, 0)])
      .hole(hole_d)
)

# Export the result as STL
result.val().exportStl("CoT.stl")
