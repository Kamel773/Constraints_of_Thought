from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
base_length = 1.10769
base_width = 0.474725
base_height = 0.18989
base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Step 2: Define the cylindrical shape with a diameter half the length of the base and a height equal to the width of the base.
cylinder_diameter = base_length / 2
cylinder_height = base_width
cylinder = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)

# Step 3: Position the cylinder on top of the base such that it partially protrudes from the base.
cylinder = cylinder.translate((base_length / 2, base_width / 2, base_height))

# Step 4: Add a connector box with the same diameter and half the height of the cylinder, aligned centrally on top of the cylinder.
connector_diameter = cylinder_diameter
connector_height = cylinder_height / 2
connector = cq.Workplane("XY").rect(connector_diameter, connector_diameter).extrude(connector_height)
connector = connector.translate((base_length / 2, base_width / 2, base_height + cylinder_height / 2))

# Step 5: Subtract an inner cylinder with a diameter of 0.194358 units from the assembly.
inner_cylinder_diameter = 0.194358
inner_cylinder = cq.Workplane("XY").circle(inner_cylinder_diameter / 2).extrude(cylinder_height)
inner_cylinder = inner_cylinder.translate((base_length / 2, base_width / 2, base_height))

# Step 6: Subtract an inner box with dimensions equal to the diameter of the inner cylinder and positioned to cut through the center of the cylinder and connector.
inner_box_length = inner_cylinder_diameter
inner_box_width = inner_cylinder_diameter
inner_box_height = connector_height
inner_box = cq.Workplane("XY").rect(inner_box_length, inner_box_width).extrude(inner_box_height)
inner_box = inner_box.translate((base_length / 2, base_width / 2, base_height + cylinder_height / 2 - inner_box_height / 2))

# Step 7: Define the arm shape as a polyline with specified points and extrude it along the width of the base.
arm_points = [(0, 0.316484), (-0.056, 0.483119), (base_length / 2, 0.613244), (base_length / 2, 0.434708)]
arm = cq.Workplane("XY").polyline(arm_points).close().extrude(base_width)
arm = arm.translate((0, -base_width / 2, 0))

# Step 8: Rotate and translate the entire assembly to align and position it as required.
# Note: The required rotation and translation are not specified in the problem, so we will not perform any rotation or translation.
assembly = base.union(cylinder).union(connector).cut(inner_cylinder).cut(inner_box).union(arm)

# Export the assembly as an STL file
assembly.val().exportStl("Const.stl")