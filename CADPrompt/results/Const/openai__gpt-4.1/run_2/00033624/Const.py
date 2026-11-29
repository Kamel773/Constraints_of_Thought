import cadquery as cq

# Step 1: Define dimensions
length = 0.21429
width = 0.75
height = 0.21429

# Step 3: Hole parameters
diameter = 0.05371
radius = diameter / 2
padding = 0.048699

# Step 2: Create base rectangle centered at origin, base on XY plane
base = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Step 4: Calculate hole positions (along X, centered in Y and Z)
hole_x_offset = (length / 2) - padding
hole_positions = [(-hole_x_offset, 0, 0), (hole_x_offset, 0, 0)]

# Step 5 & 6: Cut through-holes along Z axis
result = base
for pos in hole_positions:
    result = (
        result.faces(">Z")
        .workplane(centerOption="CenterOfMass")
        .transformed(offset=pos)
        .hole(diameter, height + 1e-3)  # ensure through-hole
    )

# Export
result.val().exportStl("Const.stl")