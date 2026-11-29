import cadquery as cq

# Step 1: Create the base cylinder
base_cylinder_height = 0.681818
diameter = 0.681818
radius = diameter / 2

result = (
    cq.Workplane("XY")
    .circle(radius)
    .extrude(base_cylinder_height)
)

# Step 2: Create the larger circle near the top and extrude it
large_diameter = 1.5
large_radius = large_diameter / 2
large_cylinder_height = 0.252273

result = (
    result
    .faces("+Z")  # Select the top face of the first cylinder
    .workplane()
    .circle(large_radius)
    .extrude(large_cylinder_height)
)

# Export to STL
result.val().exportStl("CoT.stl")
