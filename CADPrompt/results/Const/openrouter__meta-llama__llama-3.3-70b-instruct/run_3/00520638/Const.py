from cadquery import cq

# Step 1: Create a base box with specified dimensions
length = 1.10769
width = 0.474725
height =0.18989
base = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Calculate the diameter of the cylindrical shape
cylinder_diameter = length / 2

# Step 3: Add a cylindrical shape on top of the base
cylinder = cq.Workplane("XY").circle(cylinder_diameter/2).extrude(width)
assembly = base.union(cylinder.translate((0, 0, height)))

# Step 4: Calculate the dimensions of the connector box
connector_diameter = cylinder_diameter
connector_height = width / 2

# Step 5: Add a connector box on top of the cylinder
connector = cq.Workplane("XY").rect(connector_diameter, connector_diameter).extrude(connector_height)
assembly = assembly.union(connector.translate((length/2 - connector_diameter/2, width/2 - connector_diameter/2, height + width)))

# Step 6: Calculate the diameter of the inner cylinder
inner_cylinder_diameter =0.194358

# Step 7: Subtract an inner cylinder from the assembly
inner_cylinder = cq.Workplane("XY").circle(inner_cylinder_diameter/2).extrude(width + connector_height + height)
assembly = assembly.cut(inner_cylinder.translate((length/2, width/2, 0)))

# Step 8: Calculate the dimensions of the inner box
inner_box_length = inner_cylinder_diameter
inner_box_width = inner_cylinder_diameter
inner_box_height = connector_height

# Step 9: Subtract an inner box from the assembly
inner_box = cq.Workplane("XY").rect(inner_box_length, inner_box_width).extrude(inner_box_height)
assembly = assembly.cut(inner_box.translate((length/2 - inner_box_length/2, width/2 - inner_box_width/2, height + width)))

# Step 10: Define the points of the arm polyline
arm_points = [(0, 0.316484), (-0.056, 0.483119), (length/2, 0.613244), (length/2, 0.434708)]

# Step 11: Extrude the arm shape along the width of the base
arm = cq.Workplane("XY").polyline(arm_points).close().extrude(width)
assembly = assembly.union(arm.translate((0, -width/2, 0)))

# Step 12: Rotate and translate the entire assembly
# For simplicity, we will not apply any rotation or translation here

# Export the assembly as an STL file
assembly.val().exportStl("Const.stl")