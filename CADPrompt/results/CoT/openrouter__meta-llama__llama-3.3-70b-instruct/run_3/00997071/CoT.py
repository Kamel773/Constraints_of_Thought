from cadquery import cq

# Create a new CadQuery object
obj = cq.Workplane("XY")

# Sketch the main rectangle
main_rect = obj.rect(0.636792,0.56638).extrude(0.099057)

# Add two smaller rectangles
smaller_rect1 = cq.Workplane("XY").rect(0.113207, 0.141509).translate((0.636792 - 0.113207, 0.56638/2+ 0.141509/2)).extrude(0.099057)
smaller_rect2 = cq.Workplane("XY").rect(0.113207, 0.141509).translate((0.636792 - 0.113207, -0.56638/2- 0.141509/2)).extrude(0.099057)

# Combine the shapes
combined_shape = main_rect.union(smaller_rect1).union(smaller_rect2)

# Cut a circular hole
result = combined_shape.cut(cq.Workplane("XY").circle(0.318396/2).extrude(0.099057))

# Save the object as an STL file
result.val().exportStl("CoT.stl")