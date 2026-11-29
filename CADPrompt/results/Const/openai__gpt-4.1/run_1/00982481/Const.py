import cadquery as cq

# Step 1: Create the base cylinder
base_diameter = 0.681818
base_height = 0.681818
base_radius = base_diameter / 2

base_cylinder = (
    cq.Workplane('XY')
    .circle(base_radius)
    .extrude(base_height)
)

# Step 3: Create the larger circle near the top face of the base cylinder
upper_diameter = 1.5
upper_height = 0.252273
upper_radius = upper_diameter / 2

# Move to the top face of the base cylinder (Z = base_height), create the larger circle, and extrude upwards
upper_cylinder = (
    base_cylinder
    .faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .circle(upper_radius)
    .extrude(upper_height)
)

# The final object is upper_cylinder
# Export as STL
upper_cylinder.val().exportStl("Const.stl")