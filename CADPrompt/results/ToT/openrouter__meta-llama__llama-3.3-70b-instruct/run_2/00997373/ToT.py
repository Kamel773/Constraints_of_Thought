from cadquery import cq

def create_rectangular_object():
    # Create a 3D rectangular object
    rect = cq.Workplane("XY").rect(1.5, 0.016304).extrude(1.22283)

    # Define the diameter and spacing of the cylindrical holes
    hole_diameter = 0.130435
    hole_spacing = 0.195652
    first_hole_position = 0.433378

    # Calculate the positions of the cylindrical holes
    hole_positions = [first_hole_position + i * hole_spacing for i in range(3)]

    # Create the cylindrical holes
    holes = []
    for position in hole_positions:
        hole = cq.Workplane("XY").circle(hole_diameter / 2).extrude(0.016304)
        hole = hole.translate((position, 0, 1.22283 / 2))
        holes.append(hole)

    # Subtract the cylindrical holes from the rectangular object
    result = rect
    for hole in holes:
        result = result.cut(hole)

    return result

# Save the output as an STL file
result = create_rectangular_object()
result.val().exportStl("ToT.stl")