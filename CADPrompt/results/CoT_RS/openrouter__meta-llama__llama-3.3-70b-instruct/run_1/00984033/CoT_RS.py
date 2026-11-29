from cadquery import cq

# Define the rectangle
result = cq.Workplane("XY").rect(1.5, 0.017559).extrude(0.546823)

# Cut out three circular holes
hole_diameter = 0.301003
hole_spacing = hole_diameter + 0.050167
hole1_x = 0.446488
hole1_y = 0.050167

result = (result
   .faces(">Z").workplane()
   .pushPoints([(hole1_x, hole1_y),
                  (hole1_x + hole_spacing, hole1_y),
                  (hole1_x + 2 * hole_spacing, hole1_y)])
   .hole(hole_diameter / 2)
)

# Rotate the final part 180 degrees around the Z-axis
result = result.rotate((0, 0, 0), (0, 0, 1), 180)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")