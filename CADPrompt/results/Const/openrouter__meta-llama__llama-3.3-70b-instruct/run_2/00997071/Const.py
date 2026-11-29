from cadquery import cq

# Step 1: Sketch the main rectangle with specified dimensions.
main_rect = cq.Workplane("XY").rect(0.636792, 0.56638)

# Step 2: Calculate dimensions for the smaller rectangles.
small_length = 0.636792 + 0.113207*2
small_width = 0.141509

# Step 3: Position the smaller rectangles symmetrically on either side of the main rectangle.
small_rect1 = cq.Workplane("XY").rect(small_width, small_length).translate((-(0.636792/2 - small_width/2), 0))
small_rect2 = cq.Workplane("XY").rect(small_width, small_length).translate(((0.636792/2 - small_width/2), 0))

# Step 4: Combine the main rectangle and the smaller rectangles into a single shape.
combined_shape = (cq.Workplane("XY")
                     .add(main_rect)
                     .add(small_rect1)
                     .add(small_rect2)
                     )

# Step 5: Union the combined shape.
combined_shape = combined_shape.union()

# Step 6: Extrude the combined shape to the specified height.
height = 0.099057
extruded_shape = combined_shape.extrude(height)

# Step 7: Define the circular hole with the specified diameter.
hole_diameter = 0.318396
hole_radius = hole_diameter/2
hole = cq.Workplane("XY").circle(hole_radius).extrude(height)

# Step 8: Cut the circular hole through the extruded object.
final_shape = extruded_shape.cut(hole)

# Export the final shape to an STL file
final_shape.val().exportStl("Const.stl")