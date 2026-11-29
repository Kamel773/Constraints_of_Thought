import cadquery as cq

def create_model():
    # Define dimensions
    length = 1.10769
    width = 0.474725
    height = 0.18989
    cylinder_diameter = length / 2
    cylinder_height = width
    connector_height = cylinder_height / 2
    inner_cylinder_diameter = 0.194358
    inner_box_size = inner_cylinder_diameter
    
    # Create base box
    base = cq.Workplane("XY").rect(length, width).extrude(height)
    
    # Create cylinder
    cylinder = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)
    cylinder = cylinder.translate((length / 2 - cylinder_diameter / 2, 0, height))
    
    # Create connector box
    connector = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(connector_height)
    connector = connector.translate((length / 2 - cylinder_diameter / 2, 0, height + cylinder_height))
    
    # Create inner cylinder
    inner_cylinder = cq.Workplane("XY").circle(inner_cylinder_diameter / 2).extrude(cylinder_height + connector_height + height)
    inner_cylinder = inner_cylinder.translate((length / 2 - inner_cylinder_diameter / 2, 0, 0))
    
    # Create inner box
    inner_box = cq.Workplane("XY").rect(inner_box_size, inner_box_size).extrude(cylinder_height + connector_height + height)
    inner_box = inner_box.translate((length / 2 - inner_box_size / 2, 0, 0))
    
    # Create arm
    arm_points = [(0, 0.316484), (-0.056, 0.483119), (length / 2, 0.613244), (length / 2, 0.434708)]
    arm = cq.Workplane("XY").polyline(arm_points).close().extrude(width)
    arm = arm.translate((0, -width / 2, height + cylinder_height + connector_height))
    
    # Assemble model
    model = base.union(cylinder).union(connector).union(arm)
    model = model.cut(inner_cylinder).cut(inner_box)
    
    # Rotate and translate model
    model = model.rotate((0, 0, 0), (0, 0, 1), 45).translate((0, 0, 10))
    
    return model

def main():
    model = create_model()
    cq.exporters.export(model.val(), "ToT.stl")

if __name__ == "__main__":
    main()