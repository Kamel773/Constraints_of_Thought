from cadquery import cq

# Define the outer cylinder parameters
outer_diameter = 0.07812
outer_radius = outer_diameter / 2
height = 0.75

# Define the inner cylinder parameters for the hollow part
inner_diameter = 0.046741
inner_radius = inner_diameter / 2

# Create the outer cylinder using CADQuery
outer_cylinder = cq.Workplane("XY").cylinder(radius=outer_radius, height=height)

# Create the inner cylinder for the hollow part using CADQuery
inner_cylinder = cq.Workplane("XY").cylinder(radius=inner_radius, height=height)

# Subtract the inner cylinder from the outer cylinder to create the hollow effect
hollow_cylinder = outer_cylinder - inner_cylinder

# Translate the hollow cylinder along the Z-axis by half its height to center it vertically
centered_cylinder = hollow_cylinder.translate((0, 0, height/2))

centered_cylinder.val().exportStl("Const.stl")