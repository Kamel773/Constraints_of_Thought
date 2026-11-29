import cadquery as cq

# Units: inches
# Step 1: Create a square base with specified dimensions
square_length = 1.3125  # inches
square_width = 1.3125   # inches
plate_thickness = 0.0625  # inches

# Step 2: Extrude the square to form a thin plate
plate = (
    cq.Workplane("XY")
    .rect(square_length, square_width)
    .extrude(plate_thickness)
)

# Step 3: Position four circular holes near each corner of the square base
hole_diameter = 0.05  # inches
hole_edge_offset = 0.125  # Distance from each hole center to the nearest corner

# Corner coordinates (relative to center at (0,0))
half_x = square_length / 2
half_y = square_width / 2
corner_offsets = [
    ( half_x - hole_edge_offset,  half_y - hole_edge_offset),  # Top right
    (-half_x + hole_edge_offset,  half_y - hole_edge_offset),  # Top left
    (-half_x + hole_edge_offset, -half_y + hole_edge_offset),  # Bottom left
    ( half_x - hole_edge_offset, -half_y + hole_edge_offset),  # Bottom right
]

# Step 4: Cut the four corner holes through the base plate
plate_with_holes = plate.faces('>Z').workplane()
for (x, y) in corner_offsets:
    plate_with_holes = plate_with_holes.hole(hole_diameter, depth=plate_thickness)
    plate_with_holes = plate_with_holes.moveTo(x, y)
# The above loop leaves the workplane at the last hole position. Instead, collect all holes in one go:
# More robust approach:
plate_with_holes = (
    plate.faces('>Z').workplane()
    .pushPoints(corner_offsets)
    .hole(hole_diameter, depth=plate_thickness)
)

# Step 5: Create a hollow cylinder with specified outer and inner diameters
outer_diameter = 1.0      # inches
inner_diameter = 0.9375   # inches
cylinder_height = 0.6875  # inches

# Step 6: Extrude the hollow cylinder
cylinder_outer = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(cylinder_height)
)
cylinder_inner = (
    cq.Workplane("XY")
    .circle(inner_diameter / 2)
    .extrude(cylinder_height)
)

# Step 7: Subtract the inner cylinder from the outer to make it hollow
hollow_cylinder = cylinder_outer.cut(cylinder_inner)

# Step 8: Align the hollow cylinder concentrically with the base plate and intersect them at the center
# The base plate's top face is at Z = plate_thickness; 
# To intersect, center the cylinder so its bottom is flush with the bottom of the plate,
# or (to "extend through"), align their centers at Z=0.
# We'll align the cylinder so its base is at Z = 0 (same as plate's base)

# Step 9: Combine the hollow cylinder and the base plate into one assembly
assembly = plate_with_holes.union(hollow_cylinder)

# Step 10: Translate the entire assembly upward along the Z-axis
final_model = assembly.translate((0, 0, 0.03125))

# Export to STL
final_model.val().exportStl("Const.stl")