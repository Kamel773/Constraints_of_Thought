from cadquery import cq

# Create a rectangular base plate with specified dimensions
rect_length = 0.525
rect_width = 0.75
rect_height = 0.1125
rect = cq.Workplane("XY").rect(rect_length, rect_width).extrude(rect_height)

# Define an isosceles trapezium sketch with specified base lengths and height
trap_longer_base = 0.525
trap_shorter_base = 0.3
trap_height = 0.1125
trap = (cq.Workplane("XY")
       .moveTo(trap_shorter_base/2, 0)
       .lineTo(trap_longer_base/2, trap_height)
       .lineTo(-trap_longer_base/2, trap_height)
       .lineTo(-trap_shorter_base/2, 0)
       .close()
       .extrude(rect_width))

# Attach the smaller base of the trapezium to one of the longer edges of the rectangle
combined = rect.union(trap.translate((0, -rect_width/2 + trap_height/2, 0)))

# Extrude the combined sketch of the rectangle and trapezium by the width of the rectangle
result = combined

# Adjust the position of the trapezium to ensure proper alignment and centering
final_result = result

# Save the result as an STL file
final_result.val().exportStl("Const.stl")