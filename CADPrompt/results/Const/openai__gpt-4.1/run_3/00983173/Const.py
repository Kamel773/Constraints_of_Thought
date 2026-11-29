import cadquery as cq

# Step 1 & 2: Create a square base plate and extrude it
base_length = 1.3125  # inches
base_width = 1.3125   # inches
base_thickness = 0.0625  # inches

base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Step 3: Place four circular holes near the corners
hole_diameter = 0.05  # inches
hole_offset = 0.125  # distance from each corner to hole center

# Calculate hole positions (relative to center of base)
hole_positions = [
    ( base_length/2 - hole_offset,  base_width/2 - hole_offset),  # Top right
    (-base_length/2 + hole_offset,  base_width/2 - hole_offset),  # Top left
    (-base_length/2 + hole_offset, -base_width/2 + hole_offset),  # Bottom left
    ( base_length/2 - hole_offset, -base_width/2 + hole_offset),  # Bottom right
]

# Step 4: Cut the four corner holes through the base plate
for (x, y) in hole_positions:
    base = (
        base.faces(">Z")
        .workplane(centerOption="CenterOfMass")
        .pushPoints([(x, y)])
        .hole(hole_diameter)
    )

# Step 5 & 6: Create a hollow cylinder (tube) and extrude it
outer_diameter = 1.0     # inches
inner_diameter = 0.9375  # inches
cylinder_height = 0.6875 # inches

cylinder = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .circle(inner_diameter/2)
    .extrude(cylinder_height)
)

# Step 7 & 8: Align and position the cylinder so its base sits on top of the square base
# The cylinder is centered, so move it in Z so its bottom is at base_thickness (i.e., on top of the plate)
cylinder = cylinder.translate((0, 0, base_thickness))

# Step 9: Combine base and cylinder into one assembly and translate along Z-axis
assembly = base.union(cylinder)

# Translate assembly up by 0.03125 inches along Z-axis
final_part = assembly.translate((0, 0, 0.03125))

# Export as STL
final_part.val().exportStl("Const.stl")