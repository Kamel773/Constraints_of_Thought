from cadquery import cq

# Step 1: Sketch a main rectangle with dimensions 0.636792 units in length and 0.56638 units in width.
main_rect = cq.Workplane("XY").rect(0.636792, 0.56638).extrude(0.099057)

# Step 2: Add two smaller rectangles, each with dimensions 0.636792 + 0.113207*2 units in length and 0.141509 units in width, positioned symmetrically on either side of the main rectangle, connected at the center of its longer edges.
smaller_rect_length = 0.636792 + 0.113207*2
smaller_rect_width = 0.141509
smaller_rect1 = cq.Workplane("XY").rect(smaller_rect_length, smaller_rect_width).translate((0, -0.28319)).extrude(0.099057)
smaller_rect2 = cq.Workplane("XY").rect(smaller_rect_length, smaller_rect_width).translate((0, 0.28319)).extrude(0.099057)
combined_shape = main_rect.union(smaller_rect1).union(smaller_rect2)

# Step 3: The combined shape is already extruded, so no need for this step.

# Step 4: Cut a circular hole with a diameter of 0.318396 units through the center of the extruded object.
hole_diameter = 0.318396
hole_radius = hole_diameter / 2
final_shape = combined_shape.cut(cq.Workplane("XY").circle(hole_radius).extrude(0.099057))

# Save the output as an STL file
final_shape.val().exportStl("MCTS.stl")