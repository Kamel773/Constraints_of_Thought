import cadquery as cq

# Step 1: Define parameters
height = 0.75
outer_diameter = 0.85714
inner_diameter = 0.535714
outer_radius = outer_diameter / 2
inner_radius = inner_diameter / 2

# Step 2: Create the outer cylinder
outer_cylinder = cq.Workplane("XY").circle(outer_radius).extrude(height)

# Step 3: Create the inner hole by cutting a smaller cylinder from the outer one
hollow_cylinder = outer_cylinder.faces("<Z").workplane().circle(inner_radius).cutThruAll()

# Step 4: Export the result as STL
hollow_cylinder.val().exportStl("CoT.stl")
