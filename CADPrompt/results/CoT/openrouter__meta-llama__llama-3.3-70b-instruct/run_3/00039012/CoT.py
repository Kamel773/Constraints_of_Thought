from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY')

# Define the inner and outer circle parameters
inner_diameter = 0.70248  # inches
inner_radius = inner_diameter / 2
outer_diameter = 0.825  # inches
outer_radius = outer_diameter / 2
height = 0.75  # inches
flange_height = 0.01125  # inches

# Create the inner cylinder (positive extrusion)
inner_cylinder = cq.Workplane('XY').circle(inner_radius).extrude(height)

# Create the outer cylinder (negative extrusion) for the flange
outer_cylinder = cq.Workplane('XY').circle(outer_radius).extrude(height + flange_height)

# Combine the inner cylinder and the outer cylinder (flange) using boolean operations
pipe = outer_cylinder.cut(inner_cylinder)

# Create the hollow pipe by subtracting the inner cylinder from the outer cylinder
hollow_pipe = pipe.faces('>Z').fillet(0.01)

# Save the output as an STL file
result = hollow_pipe.val().exportStl("CoT.stl")