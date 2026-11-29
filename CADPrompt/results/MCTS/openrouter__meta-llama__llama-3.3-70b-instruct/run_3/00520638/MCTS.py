from cadquery import cq

# Define the dimensions
length = 1.10769
width = 0.474725
height = 0.18989
cylinder_diameter = length / 2
cylinder_height = width
connector_diameter = cylinder_diameter
connector_height = cylinder_height / 2
inner_cylinder_diameter = 0.194358
inner_box_size = inner_cylinder_diameter

# Step 1: Sketch the base box
base_box = (cq.Workplane("XY")
              .rect(length, width)
              .extrude(height))

# Step 2: Create a cylindrical shape
cylinder = (cq.Workplane("XY")
             .circle(cylinder_diameter / 2)
             .extrude(cylinder_height))

# Position the cylinder on top of the base
cylinder = cylinder.translate((0, 0, height))

# Step 3: Add a connector box
connector = (cq.Workplane("XY")
              .circle(connector_diameter / 2)
              .extrude(connector_height))

# Position the connector on top of the cylinder
connector = connector.translate((0, 0, cylinder_height + height))

# Create the inner cylinder
inner_cylinder = (cq.Workplane("XY")
                  .circle(inner_cylinder_diameter / 2)
                  .extrude(cylinder_height + connector_height + height))

# Position the inner cylinder
inner_cylinder = inner_cylinder.translate((0, 0, height))

# Create the inner box
inner_box = (cq.Workplane("XY")
             .rect(inner_box_size, inner_box_size)
             .extrude(inner_box_size))

# Position the inner box
inner_box = inner_box.translate((length / 2 - inner_box_size / 2, width / 2 - inner_box_size / 2, height))

# Create the arm
arm_points = [(0, 0.316484), (-0.056, 0.483119), (length / 2, 0.613244), (length / 2, 0.434708)]
arm = (cq.Workplane("XY")
       .polyline(arm_points)
       .close()
       .extrude(width))

# Position the arm
arm = arm.translate((0, -width / 2, height))

# Combine all the parts
result = base_box.union(cylinder).union(connector)
result = result.cut(inner_cylinder)
result = result.cut(inner_box)
result = result.union(arm)

# Rotate and translate the entire assembly
result = result.rotate((0, 0, 0), (0, 0, 1), 0)
result = result.translate((0, 0, 0))

# Save the result
result.val().exportStl("MCTS.stl")