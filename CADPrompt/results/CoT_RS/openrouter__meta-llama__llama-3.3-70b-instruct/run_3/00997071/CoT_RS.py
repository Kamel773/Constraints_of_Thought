from cadquery import cq

# Create a new CadQuery assembly
result = cq

# Sketch the main rectangle
main_rect = cq.Workplane("XY").rect(0.636792,0.56638).extrude(0.099057)

# Add two smaller rectangles
smaller_rect = cq.Workplane("XY").rect(0.636792 + 0.113207*2, 0.141509).extrude(0.099057)
combined_shape = main_rect.union(smaller_rect.translate((0, 0.56638/2 + 0.141509/2)))
combined_shape = combined_shape.union(smaller_rect.translate((0, -0.56638/2 - 0.141509/2)))

# Cut a circular hole
hole = cq.Workplane("XY").circle(0.318396/2).extrude(0.099057)
final_shape = combined_shape.cut(hole)

# Save the final shape as an STL file
final_shape.val().exportStl("CoT_RS.stl")