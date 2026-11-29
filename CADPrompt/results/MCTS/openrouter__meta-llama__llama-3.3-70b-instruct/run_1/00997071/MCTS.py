from cadquery import cq

# Step 1: Sketch a main rectangle with dimensions 0.636792 units in length and 0.56638 units in width.
main_rect = cq.Workplane("XY").rect(0.636792, 0.56638)

# Step 2: Add two smaller rectangles, each with dimensions 0.636792 + 0.113207*2 units in length and 0.141509 units in width, positioned symmetrically on either side of the main rectangle, connected at the center of its longer edges.
smaller_rect_length = 0.636792 + 0.113207*2
smaller_rect_width = 0.141509
smaller_rect1 = (cq.Workplane("XY")
                 .rect(smaller_rect_length, smaller_rect_width)
                 .translate((0, 0.28319)) # Position on one side of the main rectangle
                 )
smaller_rect2 = (cq.Workplane("XY")
                 .rect(smaller_rect_length, smaller_rect_width)
                 .translate((0, -0.28319)) # Position on the other side of the main rectangle
                 )
combined_sketch = main_rect.val().union(smaller_rect1.val()).union(smaller_rect2.val())

# Step 3: Extrude the combined sketch of the main rectangle and smaller rectangles to a height of 0.099057 units.
extuded_obj = combined_sketch.extrude(0.099057)

# Step 4: Cut a circular hole with a diameter of 0.318396 units through the center of the extruded object.
circular_hole = (cq.Workplane("XY")
                .circle(0.318396/2)
                .extrude(0.099057)
                )
final_obj = extuded_obj.cut(circular_hole)

# Save the output as an STL file
final_obj.val().exportStl("MCTS.stl")