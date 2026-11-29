from cadquery import cq

def create_complex_object():
    # Create a rectangular base plate with specified dimensions
    length = 0.9375
    width = 1.5
    height = 0.375
    base_plate = cq.Workplane("XY").rect(length, width).extrude(height)

    # Design an L-shaped sketch with specified arm dimensions
    L_shape_arm1_length = 0.234375
    L_shape_arm1_height = 0.328125
    L_shape_arm2_length = length
    L_shape = (
        cq.Workplane("XY")
        .moveTo(0, 0)
        .line(L_shape_arm1_length, 0)
        .line(0, L_shape_arm1_height)
        .line(L_shape_arm2_length - L_shape_arm1_length, 0)
        .close()
        .extrude(L_shape_arm1_height)
    )

    # Position the L-shaped sketch on top of the rectangular base plate, aligning it with one corner
    L_shape = L_shape.translate((0, 0, height))

    # Extrude the L-shaped sketch upwards to create an L-shaped block on top of the rectangular block
    L_shape = L_shape.faces("<Z").workplane().rect(L_shape_arm1_length, L_shape_arm1_height).extrude(height)

    # Combine the base plate and the L-shaped block
    complex_object = base_plate.union(L_shape)

    # Center the entire structure vertically by translating it by half the height of the base block
    complex_object = complex_object.translate((0, 0, -height / 2))

    return complex_object

result = create_complex_object().val().exportStl("Const.stl")