import cadquery as cq

# Step 1: Create base cylinder with specified height and diameter
base_diameter = 0.681818
base_height = 0.681818
base_cylinder = cq.Workplane("XY").circle(base_diameter / 2).extrude(base_height)

# Step 2: (Already extruded in step 1)
# base_cylinder is now a solid cylinder

# Step 3: Create a larger circle (diameter 1.5) on top face of the base cylinder
large_diameter = 1.5
large_cylinder_height = 0.252273
# Move to the top face of the base cylinder
large_cylinder = (
    base_cylinder
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(large_diameter / 2)
    .extrude(large_cylinder_height)
)

# Step 4: The resulting solid is the combination of both cylinders
result = large_cylinder

# Export as STL
result.val().exportStl("Const.stl")