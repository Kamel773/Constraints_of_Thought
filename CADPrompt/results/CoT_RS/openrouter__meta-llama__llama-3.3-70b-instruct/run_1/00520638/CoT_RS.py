from cadquery import cq

def create_complex_part():
    # Define the dimensions
    length = 1.10769
    width = 0.474725
    height = 0.18989
    cylinder_diameter = length / 2
    cylinder_height = width
    connector_diameter = cylinder_diameter
    connector_height = cylinder_height / 2
    inner_cylinder_diameter = 0.194358
    inner_box_dimensions = (inner_cylinder_diameter, inner_cylinder_diameter, connector_height)

    # Create the base box
    base = cq.Workplane("XY").rect(length, width).extrude(height)

    # Create the cylindrical shape
    cylinder = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)

    # Position the cylinder on top of the base
    cylinder = cylinder.translate((0, 0, height))

    # Create the connector box
    connector = cq.Workplane("XY").circle(connector_diameter / 2).extrude(connector_height)

    # Position the connector on top of the cylinder
    connector = connector.translate((0, 0, cylinder_height))

    # Create the inner cylinder
    inner_cylinder = cq.Workplane("XY").circle(inner_cylinder_diameter / 2).extrude(cylinder_height + connector_height)

    # Create the inner box
    inner_box = cq.Workplane("XY").rect(inner_cylinder_diameter, inner_cylinder_diameter).extrude(connector_height)

    # Position the inner box to cut through the center of the cylinder and connector
    inner_box = inner_box.translate((0, 0, cylinder_height / 2))

    # Create the arm shaped like a polyline
    arm_points = [(0, 0.316484), (-0.056, 0.483119), (length / 2, 0.613244), (length / 2, 0.434708)]
    arm = cq.Workplane("XY").polyline(arm_points).close().extrude(width)

    # Rotate and translate the entire assembly
    assembly = base.union(cylinder).union(connector).cut(inner_cylinder).cut(inner_box).union(arm)
    assembly = assembly.rotate((0, 0, 0), (1, 0, 0), 45).translate((0, 0, 1))

    return assembly

result = create_complex_part()
result.val().exportStl("CoT_RS.stl")