from cadquery import cq

# Define the first trapezoidal prism's dimensions
base_length_1 = 1.11043
base_length_2 = 1.27908
top_length_1 = 0.55953
top_length_2 = 0.619642
height_1 = 0.625913
height_2 = 0.75
width_1 = 1.0011
width_2 = 0.201835

# Create the first trapezoidal prism
trapezoid_1 = (cq.Workplane("XY")
              .rect(base_length_1, width_1)
              .extrude(height_1)
              .faces("<Z")
              .rect(top_length_1, width_1)
              .extrude(-height_1)
              .combine()
               )

# Create the second trapezoidal prism
trapezoid_2 = (cq.Workplane("XY")
              .rect(base_length_2, width_2)
              .extrude(height_2)
              .faces("<Z")
              .rect(top_length_2, width_2)
              .extrude(-height_2)
              .combine()
               )

# Attach the second trapezoid to one side of the first trapezoid
assembly = trapezoid_1.union(trapezoid_2.translate(vec=((base_length_1 - base_length_2) / 2, 0)))

# Save the assembly as an STL file
assembly.val().exportStl("Const.stl")