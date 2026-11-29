from cadquery import cq

# Step 1: Create two overlapping circles for the outer shape
 circle1 = cq.Workplane("XY").circle(0.489821).translate((0,0))
 circle2 = cq.Workplane("XY").circle(0.489821).translate((0.260308, 0))

 # Step 2: Create two smaller overlapping circles for the cutouts
 circle3 = cq.Workplane("XY").circle(0.319623).translate((0,0))
 circle4 = cq.Workplane("XY").circle(0.319623).translate((0.260308, 0))

 # Step 3: Combine the outer circles using a union operation
 outer_shape = circle1.union(circle2)

 # Step 4: Combine the cutout circles using a union operation
 cutout_shape = circle3.union(circle4)

 # Step 5: Subtract the cutout shape from the outer shape
 resulting_shape = outer_shape.cut(cutout_shape)

 # Step 6: Extrude the resulting 2D shape to a height of 0.006808 units
 extruded_shape = resulting_shape.extrude(0.00688)

 # Export the final shape as an STL file
 extruded_shape.val().exportStl("Const.stl")