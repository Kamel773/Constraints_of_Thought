import cadquery as cq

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

# Create the base box
base = cq.Workplane("XY").rect(length, width).extrude(height)

# Create the cylindrical shape
cylinder = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)

# Position the cylinder on top of the base
cylinder = cylinder.translate((0,0, height))

# Create the connector box
connector = cq.Workplane("XY").circle(connector_diameter / 2).extrude(connector_height)

# Position the connector on top of the cylinder
connector = connector.translate((0, 0, cylinder_height + height))

# Create the inner cylinder
inner_cylinder = cq.Workplane("XY").circle(inner_cylinder_diameter / 2).extrude(cylinder_height + connector_height + height)

# Position the inner cylinder at the center of the assembly
inner_cylinder = inner_cylinder.translate((0,0, height / 2 + cylinder_height / 2 + connector_height / 2))

# Create the inner box
inner_box = cq.Workplane("XY").rect(inner_box_size, inner_box_size).extrude(cylinder_height + connector_height + height)

# Position the inner box at the center of the assembly
inner_box = inner_box.translate((0,0, height / 2 + cylinder_height / 2 + connector_height / 2))

# Combine the shapes
assembly = base.union(cylinder).union(connector)

# Subtract the inner shapes
assembly = assembly.cut(inner_cylinder).cut(inner_box)

# Create the arm shaped like a polyline
arm = cq.Workplane("XY").polyline([(0, 0.316484), (-0.056, 0.483119), (length/2, 0.613244), (length/2, .434708)]).close().extrude(width)

# Add the arm to the assembly
assembly = assembly.union(arm)

# Rotate and translate the assembly
assembly = assembly.rotate((0, 0, 0), (0, 1, 0),90).translate((0, 0, 0))

# Save the output
assembly.val().exportStl("ToT.stl")