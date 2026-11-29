from cadquery import Assembly
from cadquery import cq

# Create a new CadQuery assembly
assemb = Assembly()

# Create a new CadQuery workplane
wp = cq.Workplane("XY")

# Sketch the main rectangle
main_rect = wp.rect(0.636792, 0.56638).extrude(0.099057)

# Add two smaller rectangles to the main rectangle
small_rect1 = wp.rect(0.113207, 0.141509).translate((0.636792 - 0.113207 / 2, 0.56638 / 2 + 0.141509 / 2)).extrude(0.099057)
small_rect2 = wp.rect(0.113207, 0.141509).translate((0.636792 - 0.113207 / 2, -0.56638 / 2 - 0.141509 / 2)).extrude(0.099057)
combined_shape = main_rect.union(small_rect1).union(small_rect2)

# Cut a circular hole with a diameter of 0.318396 units through the center of the extruded object
circular_hole = wp.circle(0.318396 / 2).extrude(0.099057)
final_shape = combined_shape.cut(circular_hole)

# Save the final shape as an STL file
final_shape.val().exportStl("CoT_RS.stl")