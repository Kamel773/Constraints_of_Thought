from cadquery import cq

# Create a sketch of the first rectangle with specified dimensions.
rect1 = cq.Workplane("XY").rect(0.475652, 0.049547).extrude(0.317101)

# Create a sketch of the second rectangle with the same length but a smaller width.
rect2 = cq.Workplane("XY").rect(0.475652, 0.198188).extrude(0.317101)

# Center the second rectangle at the same position as the first rectangle.
# Since both rectangles have the same length, we can simply place the second rectangle on top of the first one.
combined_rect = rect1.union(rect2.translate(cq.Vector(0, 0, 0.317101)))

# Export the final object as an STL file.
combined_rect.val().exportStl("Const.stl")