from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 1.10769
width = 0.474725
height =0.18989
base = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Calculate the diameter of the cylinder based on the base length.
cylinder_diameter = length / 2

# Step 3: Add a cylindrical shape on top of the base with calculated diameter and specified height.
cylinder_height = width
cylinder = cq.Workplane("XY").circle(cylinder_diameter/2).extrude(cylinder_height)
assembly = base.union(cylinder.translate((0, 0, height)))

# Step 4: Create a connector box with the same diameter as the cylinder and half its height.
connector_diameter = cylinder_diameter
connector_height = cylinder_height / 2
connector = cq.Workplane("XY").rect(connector_diameter, connector_diameter).extrude(connector_height)
assembly = assembly.union(connector.translate((length/2 - connector_diameter/2, width/2 - connector_diameter/2, height + cylinder_height)))

# Step 5: Position the connector box centrally on top of the cylinder.
# This is already handled in the previous step.

# Step 6: Define the dimensions of the inner cylinder.
inner_cylinder_diameter =0.194358

# Step 7: Subtract the inner cylinder from the assembly.
inner_cylinder = cq.Workplane("XY").circle(inner_cylinder_diameter/2).extrude(cylinder_height + connector_height + height)
assembly = assembly.cut(inner_cylinder.translate((length/2, width/2, 0)))

# Step 8: Define the dimensions of the inner box based on the inner cylinder diameter.
inner_box_length = inner_cylinder_diameter
inner_box_width = inner_cylinder_diameter
inner_box_height = connector_height

# Step 9: Subtract the inner box from the assembly.
inner_box = cq.Workplane("XY").rect(inner_box_length, inner_box_width).extrude(inner_box_height)
assembly = assembly.cut(inner_box.translate((length/2 - inner_box_length/2, width/2 - inner_box_width/2, height + cylinder_height)))

# Step 10: Define the points of the polyline for the arm shape.
arm_points = [(0, 0.316484), (-0.056, 0.483119), (length/2, 0.613244), (length/2, 0.434708)]

# Step 11: Extrude the arm shape along the width of the base.
arm = cq.Workplane("XY").polyline(arm_points).close().extrude(width)
assembly = assembly.union(arm.translate((0, 0, height)))

# Step 12: Rotate and translate the entire assembly to the required position.
# For demonstration purposes, we'll use a rotation of 45 degrees and a translation of (1, 1, 1).
required_angle = 45
required_position = (1, 1, 1)
assembly = assembly.rotate((0, 0, 0), (0, 0, 1), required_angle).translate(required_position)

# Save the output as an STL file.
assembly.val().exportStl("Const.stl")