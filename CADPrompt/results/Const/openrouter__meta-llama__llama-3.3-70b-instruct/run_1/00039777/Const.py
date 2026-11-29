from cadquery import cq


def create_pentagon_like_object():
    # Define the vertices of the pentagon-like shape
    vertices = [(0, 0), (0.725228, 0), (0.932436, 0.725228/4 + 0.0155), (1.05676, 0.725228/2), (0.932436, 0.725228 - (0.725228/4 + 0.0155)), (0.725228, 0.725228), (0, 0.725228)]

    # Create a polygon from the defined vertices
    polygon = cq.Workplane().polyline(vertices).close()

    # Break down the top two edges of the pentagon into two edges at an obtuse angle
    edge1 = cq.Workplane().moveTo(0.932436, 0.725228/4 + 0.0155).lineTo(1.05676, 0.725228/2)
    edge2 = cq.Workplane().moveTo(1.05676, 0.725228/2).lineTo(0.932436, 0.725228 - (0.725228/4 + 0.0155))

    # Extrude the pentagon-like shape to the specified height
    height = 0.103604
    extruded_shape = polygon.extrude(height)

    # Translate the extruded shape for proper orientation
    translation_vector = (0, 0, 0)
    translated_shape = extruded_shape.translate(translation_vector)

    # Rotate the translated shape for proper orientation
    rotation_axis = (0, 0, 1)
    rotation_angle = 0
    rotated_shape = translated_shape.rotate(rotation_axis, rotation_angle)

    return rotated_shape.val()

# Create the pentagon-like object and export it as an STL file
result = create_pentagon_like_object()
result.exportStl("Const.stl")