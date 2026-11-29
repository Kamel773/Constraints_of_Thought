from cadquery import cq

cq.Workplane = cq.Workplane
# Create a new CadQuery assembly
result = (cq.Workplane("XY")
             # Create the first circle
             .circle(0.489821).tag('first_circle')
             # Create the second circle, offset along the x-axis
             .circle(0.489821).center(0.260308, 0).tag('second_circle')
             # Combine the two circles using union
             .union(
                 cq.Workplane("XY")
                 .circle(0.489821).center(0.260308, 0).tag('second_circle')
             )
             # Create the first smaller circle as a cutout
             .circle(0.319623).tag('first_cutout')
             # Create the second smaller circle as a cutout, offset along the x-axis
             .circle(0.319623).center(0.260308, 0).tag('second_cutout')
             # Combine the cutouts using union
             .union(
                 cq.Workplane("XY")
                 .circle(0.319623).center(0.260308, 0).tag('second_cutout')
             )
             # Subtract the cutouts from the original shape
             .cut(
                 cq.Workplane("XY")
                 .circle(0.319623).tag('first_cutout')
             )
             .cut(
                 cq.Workplane("XY")
                 .circle(0.319623).center(0.260308, 0).tag('second_cutout')
             )
             # Extrude the resulting 2D shape to a height of 0.006808 units
             .extrude(0.006808)
             )
# Save the result to an STL file
result.val().exportStl("CoT.stl")