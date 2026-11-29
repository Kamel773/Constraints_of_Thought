import cadquery as cq

# Dimensions
large_cyl_height = 0.75
large_cyl_diameter = 0.470339
large_cyl_radius = large_cyl_diameter / 2

second_cyl_height = 0.082627
second_cyl_diameter = 0.152542
second_cyl_radius = second_cyl_diameter / 2

third_cyl_height = 0.190678
third_cyl_diameter = 0.075981
third_cyl_radius = third_cyl_diameter / 2

# Padding from edge
padding = 0.247881

# Compute offset for the center of the second cylinder
second_cyl_offset = large_cyl_radius - padding

# Step 1: Create the large base cylinder
result = (
    cq.Workplane("XY")
    .circle(large_cyl_radius)
    .extrude(large_cyl_height)
)

# Step 2: Add the second (smaller) cylinder, positioned on the bottom face (Z=0), offset along Y
result = (
    result
    .faces("<Z")  # Select the bottom face
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(0, -second_cyl_offset, 0))
    .circle(second_cyl_radius)
    .extrude(second_cyl_height)
)

# Step 3: Add the third (smallest) cylinder, concentric with the second, protruding from its top
result = (
    result
    .faces("<Z")  # Select the bottom face again
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(0, -second_cyl_offset, second_cyl_height))
    .circle(third_cyl_radius)
    .extrude(third_cyl_height)
)

# Step 4: Rotate the entire assembly by -90 degrees around the Y axis
result = result.rotate((0,0,0), (0,1,0), -90)

# Export as STL
result.val().exportStl("MCTS.stl")