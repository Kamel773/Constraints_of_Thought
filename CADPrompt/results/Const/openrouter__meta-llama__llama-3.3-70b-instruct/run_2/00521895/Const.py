from cadquery import cq

# Define the dimensions of the rectangular prism
length = 1.0
width = 0.75
height = 0.75

cylinder_diameter = 0.5
cylinder_height = 0.75

# Create a rectangular prism with the given dimensions
rectangular_prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Extrude the rectangular prism
extruded_rectangle = rectangular_prism

# Create a hollow cylinder with the given dimensions
cylinder = (cq.Workplane("XY")
              .circle(cylinder_diameter / 2)
              .extrude(cylinder_height)
              .faces("<Z").fillet(0.1))

hollow_cylinder = (cq.Workplane("XY")
                  .circle(cylinder_diameter / 2 - 0.05)
                  .extrude(cylinder_height)
                  .faces("<Z").fillet(0.1))

hollow_cylinder = cylinder.cut(hollow_cylinder)

# Position the hollow cylinder in the center of the rectangle
hollow_cylinder = hollow_cylinder.translate((0, 0, 0))

# Combine the extruded rectangle and the hollow cylinder
final_object = extruded_rectangle.union(hollow_cylinder)

# Save the final object as an STL file
final_object.val().exportStl("Const.stl")