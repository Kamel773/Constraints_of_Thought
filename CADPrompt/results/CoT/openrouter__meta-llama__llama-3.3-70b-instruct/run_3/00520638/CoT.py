from cadquery import cq

def create_part():
    # Create the base box
    length = 1.10769
    width = 0.474725
    height = 0.18989
    base = cq.Workplane("XY").rect(length, width).extrude(height)
    
    # Create the cylindrical shape
    cylinder_diameter = length / 2
    cylinder_height = width
    cylinder = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)
    
    # Position the cylinder on top of the base
    cylinder = cylinder.translate((0, 0, height))
    
    # Create the connector box
    connector_diameter = cylinder_diameter
    connector_height = cylinder_height / 2
    connector = cq.Workplane("XY").circle(connector_diameter / 2).extrude(connector_height)
    
    # Position the connector on top of the cylinder
    connector = connector.translate((0, 0, height + cylinder_height))
    
    # Subtract the inner cylinder
    inner_cylinder_diameter = 0.194358
    inner_cylinder = cq.Workplane("XY").circle(inner_cylinder_diameter / 2).extrude(cylinder_height + connector_height + height)
    
    # Subtract the inner box
    inner_box_length = inner_cylinder_diameter
    inner_box_width = inner_cylinder_diameter
    inner_box_height = connector_height
    inner_box = cq.Workplane("XY").rect(inner_box_length, inner_box_width).extrude(inner_box_height)
    
    # Position the inner box to cut through the center of the cylinder and connector
    inner_box = inner_box.translate((0, 0, height + cylinder_height + connector_height / 2))
    
    # Create the arm shaped like a polyline
    arm_points = [(0, 0.316484), (-0.056, 0.483119), (length / 2, 0.613244), (length / 2, 0.434708)]
    arm = cq.Workplane("XY").polyline(arm_points).close().extrude(width)
    
    # Rotate and translate the entire assembly
    assembly = (base + cylinder + connector - inner_cylinder - inner_box + arm)
    
    return assembly

result = create_part()
result.val().exportStl("CoT.stl")