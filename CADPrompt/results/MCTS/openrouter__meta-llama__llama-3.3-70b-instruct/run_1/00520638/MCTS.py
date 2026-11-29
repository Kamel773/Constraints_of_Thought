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

# Position the cylinder to partially protrude from the base
cylinder = cylinder.translate((0, 0, height))

# Step 3: Add a connector box
connector = (cq.Workplane("XY")
             .circle(connector_diameter / 2)
             .extrude(connector_height))

# Position the connector on top of the cylinder
connector = connector.translate((0, 0, cylinder_height + height))

# Combine the base box, cylinder, and connector
assembly = base_box.union(cylinder).union(connector)

# Subtract an inner cylinder
inner_cylinder = (cq.Workplane("XY")
                 .circle(inner_cylinder_diameter / 2)
                 .extrude(cylinder_height + connector_height + height))
assembly = assembly.cut(inner_cylinder)

# Subtract an inner box
inner_box = (cq.Workplane("XY")
            .rect(inner_box_size, inner_box_size)
            .extrude(cylinder_height + connector_height + height))
assembly = assembly.cut(inner_box)

# Add an arm shaped like a polyline
arm_points = [(0, 0.316484), (-0.056, 0.483119), (length/2, 0.613244), (length/2, 0.434708)]
arm = (cq.Workplane("XY")
       .polyline(arm_points)
       .close()
       .extrude(width))

# Position the arm
arm = arm.translate((0, -width/2, height))

# Combine the assembly and the arm
final_assembly = assembly.union(arm)

# Rotate and translate the entire assembly
final_assembly = final_assembly.rotate((0, 0, 0), (0, 0, 1), 0)
final_assembly = final_assembly.translate((0, 0, 0))

# Save the output as an STL file
final_assembly.val().exportStl("MCTS.stl")