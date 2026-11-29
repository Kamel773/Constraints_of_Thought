from cadquery import cq

# Step 1: Create a workplane for the base of the pipe
workplane = cq.Workplane("XY")

# Step 2: Define the outer circle for the flange
outer_diameter = 0.825
outer_radius = outer_diameter / 2

# Step 3: Define the inner circle for the pipe
inner_diameter = 0.70248
inner_radius = inner_diameter / 2

# Step 4: Create a positive extrusion for the inner circle
inner_extrusion_height = 0.75
inner_extrusion = workplane.circle(inner_radius).extrude(inner_extrusion_height)

# Step 5: Create a negative extrusion for the outer circle to form the flange
outer_extrusion_height = 0.01125
outer_extrusion = workplane.circle(outer_radius).extrude(outer_extrusion_height)

# Step 6: Combine the inner and outer extrusions to form the pipe with flange
pipe = inner_extrusion - outer_extrusion

# Step 7: Position the flange at the base of the pipe
flange_position = (0, 0, 0)
pipe = pipe.translate(flange_position)

# Export the pipe as an STL file
pipe.val().exportStl("Const.stl")