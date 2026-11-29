from cadquery import cq

# Step 1: Create a main rectangle with specified dimensions.
main_rect = cq.Workplane("XY").rect(0.636792, 0.56638).extrude(0.099057)

# Step 2: Calculate dimensions for the smaller rectangles.
small_length = 0.636792 + 0.113207*2
small_width = 0.141509

# Step 3: Position smaller rectangles symmetrically on either side of the main rectangle.
small_rect1 = cq.Workplane("XY").rect(small_width, small_length).translate((-(small_width/2), 0)).extrude(0.099057)
small_rect2 = cq.Workplane("XY").rect(small_width, small_length).translate(((small_width/2), 0)).extrude(0.099057)

# Step 4: Combine the main rectangle and smaller rectangles into a single shape.
combined_shape = main_rect.union(small_rect1).union(small_rect2)

# Step 5: The combined shape is already extruded, so we can skip this step.

# Step 6: Create a circular hole with specified diameter.
hole_diameter = 0.318396
hole_radius = hole_diameter/2
hole = cq.Workplane("XY").circle(hole_radius).extrude(0.099057)

# Step 7: Cut the circular hole through the center of the extruded object.
final_shape = combined_shape.cut(hole)

# Export the final shape as an STL file.
final_shape.val().exportStl("Const.stl")