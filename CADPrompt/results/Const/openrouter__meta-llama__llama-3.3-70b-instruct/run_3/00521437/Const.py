from cadquery import cq

def create_part():
    # Create a rectangular base plate with specified dimensions
    length = 0.03547
    width = 1.27689
    height = 0.14188
    base_plate = cq.Workplane("XY").rect(length, width).extrude(height)

    # Sketch two symmetric rectangles for the holes
    hole_length = 0.03547
    hole_width = 0.5677508
    hole_height = 0.094585
    hole1_x = (width - hole_width) / 2 - 0.047292 / 2
    hole2_x = (width - hole_width) / 2 + 0.047292 / 2
    hole_y = 0
    hole_z = height / 2

    # Create the hole rectangles
    hole1_rectangle = cq.Workplane("XY").rect(hole_length, hole_width).translate((hole1_x, hole_y, hole_z))
    hole2_rectangle = cq.Workplane("XY").rect(hole_length, hole_width).translate((hole2_x, hole_y, hole_z))

    # Extrude the holes negatively to create rectangular holes in the original extruded shape
    hole1 = hole1_rectangle.extrude(-hole_height)
    hole2 = hole2_rectangle.extrude(-hole_height)

    # Combine the extruded shape and the holes using Boolean operations
    final_shape = base_plate.cut(hole1).cut(hole2)

    # Translate the final part so that it is centered with an offset in the y-direction and centered in the z-direction
    translated_shape = final_shape.translate((0, 0.111555, height / 2))

    return translated_shape

result = create_part().val()
result.exportStl("Const.stl")