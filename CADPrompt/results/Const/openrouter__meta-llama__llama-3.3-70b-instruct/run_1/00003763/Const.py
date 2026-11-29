from cadquery import Assembly, Color
from cadquery.occ_impl.shapes import Solid
import cadquery as cq

# Define the parameters for the cylinders
height_1 = 0.248985
height_2 = 0.220645
height_3 = 0.070261
diameter_1 = 0.192096
diameter_2 = 0.13302
diameter_3 = 0.250707
cutout_diameter = 0.098666
total_height = height_1 + height_2 + height_3

# Create the first cylinder
first_cylinder = (cq.Workplane("XY")
                 .circle(diameter_1 / 2)
                 .extrude(height_1))

# Create the second cylinder
second_cylinder = (cq.Workplane("XY")
                   .circle(diameter_2 / 2)
                   .extrude(height_2))

# Create the third cylinder
third_cylinder = (cq.Workplane("XY")
                  .circle(diameter_3 / 2)
                  .extrude(height_3))

# Create a small circular cut-out
-cutout = (cq.Workplane("XY")
            .circle(cutout_diameter / 2)
            .extrude(total_height))

# Assemble the cylinders
assembly = Assembly()
assembly.add(first_cylinder.val(), name="first_cylinder")
assembly.add(second_cylinder.val().translate((0, 0, height_1)), name="second_cylinder")
assembly.add(third_cylinder.val().translate((0, 0, height_1 + height_2)), name="third_cylinder")

# Subtract the cut-out from the assembly
result = (first_cylinder.val()
          .union(second_cylinder.val().translate((0, 0, height_1)))
          .union(third_cylinder.val().translate((0, 0, height_1 + height_2)))
          .cut(cutout.val()))

# Export the result to STL file
result.val().exportStl("Const.stl")