from cadquery import cq

diameter_1 = 1.5
height_1 = 0.06
diameter_2 = 0.75
height_2 = 0.375
length_rect = 0.21
width_rect = 0.45
padding = 0.12

# Create the first cylinder
result = (cq.Workplane("XY").circle(diameter_1 / 2).extrude(height_1))

# Create the second cylinder
result_2 = (cq.Workplane("XY").circle(diameter_2 / 2).extrude(height_2))
result = result.union(result_2)

# Create the rectangular cutout
rectangle = (cq.Workplane("XY").rect(length_rect, width_rect).extrude(height_1))
rectangle = rectangle.translate((diameter_1 / 2 - length_rect / 2 - padding, 0, 0))

# Perform the subtraction of the rectangular cutout from the first cylinder
result = result.cut(rectangle)

# Export the result as STL file
result.val().exportStl("Const.stl")