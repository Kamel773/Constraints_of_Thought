from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane().box(1, 1, 1)

# Create a hollow right-angled triangle sketch
triangle = (cq.Workplane()
              .moveTo(0, 0)
              .lineTo(0.037173, 0)
              .lineTo(0, 0.759401)
              .close())

# Create a hollow sketch by adding a smaller triangle inside
small_triangle = (cq.Workplane()
                  .moveTo(0.001, 0.001)
                  .lineTo(0.036173, 0.001)
                  .lineTo(0.001, 0.758401)
                  .close())

# Extrude the sketch to form the 3D object
result = triangle.extrude(-0.015931)
result = result.cut(small_triangle.extrude(-0.015931))

# Save the output as an STL file
result.val().exportStl("CoT.stl")