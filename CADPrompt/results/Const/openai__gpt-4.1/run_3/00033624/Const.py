import cadquery as cq

# Step 1: Define dimensions
length = 0.21429
width = 0.75
height = 0.21429
padding = 0.048699
hole_diameter = 0.05371
hole_radius = hole_diameter / 2

# Step 2: Create the rectangular base
base = (
    cq.Workplane('XY')
    .box(length, width, height, centered=(False, False, False))
)

# Step 3: Calculate hole positions (centered vertically and at y midline)
hole_centers = [
    (padding, width / 2, height / 2),
    (length - padding, width / 2, height / 2)
]

# Step 4: Cut the two through-holes
result = base
for (x, y, z) in hole_centers:
    result = (
        result.faces('>Z')
        .workplane(origin=(0,0,height), offset=-height)
        .center(x, y)
        .hole(hole_diameter, height)
    )

# Export the final object
result.val().exportStl("Const.stl")