import cadquery as cq

# Step 1: Define parameters
base_height = 0.681818
base_diameter = 0.681818
base_radius = base_diameter / 2

ext_diameter = 1.5
ext_radius = ext_diameter / 2
ext_height = 0.252273

# Step 2: Create the base cylinder
base_cylinder = cq.Workplane("XY").circle(base_radius).extrude(base_height)

# Step 3 & 4: Create a larger circle/profile at the top face of the first cylinder
# Step 5: Extrude the larger circle upwards from the top face
top_cylinder = (
    base_cylinder
    .faces("+Z")  # select the top face
    .workplane()  # create workplane on top face
    .circle(ext_radius)
    .extrude(ext_height)
)

# Export the resulting solid as STL
# .val() ensures a single solid is exported
top_cylinder.val().exportStl("Const.stl")