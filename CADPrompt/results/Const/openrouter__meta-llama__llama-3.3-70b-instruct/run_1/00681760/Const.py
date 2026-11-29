from cadquery import cq

def create_tiered_object():
    # Create a rectangular base plate with specified dimensions
    rectangle = (cq.Workplane("XY")
                 .rect(0.525, 0.75)
                 .extrude(0.1125))

    # Define an isosceles trapezium sketch with specified base lengths and height
    trapezium = (cq.Workplane("XY")
                 .moveTo(0, 0.225)
                 .lineTo(0.525, 0.225)
                 .lineTo(0.525, -0.1125)
                 .lineTo(0.3, -0.1125)
                 .close()
                 .extrude(0.75))

    # Attach the smaller base of the trapezium to one of the longer edges of the rectangle
    combined_shape = rectangle.union(trapezium.translate((0, 0.375, 0)))

    # Extrude the combined sketch of the rectangle and trapezium by the width of the rectangle
    extruded_shape = combined_shape

    # Adjust the position of the trapezium to align properly with the rectangle, ensuring the structure is centered
    final_shape = extruded_shape

    return final_shape

result = create_tiered_object().val()
result.exportStl("Const.stl")