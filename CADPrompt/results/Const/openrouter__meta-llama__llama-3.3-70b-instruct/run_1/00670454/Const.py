from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 1.125
width = 1.5
height = 0.039474
rectangle = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2-3: Position the holes at the top-left and bottom-left of the rectangle.
hole1_length_offset = 0.108553
hole1_width_offset = 0.098684
hole2_length_offset = 0.108553
hole2_width_offset = 0.098684
hole_diameter = 0.059211
radius = hole_diameter / 2
hole1 = cq.Workplane("XY").circle(radius).extrude(height)
hole1 = hole1.translate((hole1_length_offset, hole1_width_offset, 0))
hole2 = cq.Workplane("XY").circle(radius).extrude(height)
hole2 = hole2.translate((hole2_length_offset, width - hole2_width_offset - radius*2, 0))

# Step 4-5: Create cylindrical holes at the specified positions and extrude the sketch to the specified height and subtract the holes.
final_object = rectangle - hole1 - hole2
final_object = final_object.val()
final_object.exportStl("Const.stl")