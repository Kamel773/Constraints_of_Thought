import cadquery as cq

# Step 1: Define main rectangle dimensions
length = 1.5        # X-direction
width = 0.016304    # Y-direction
height = 1.22283    # Z-direction

# Step 2: Define hole parameters
hole_diameter = 0.130435
hole_radius = hole_diameter / 2
num_holes = 3
hole_spacing = 0.195652
hole_centers_x = 0.433378  # Distance from left edge (X)
hole_centers_y = width / 2 # Centered in width (Y)

# Step 7: Choose logical starting z position for the first hole (bottommost)
# To keep all holes within the rectangle, the last hole must be at z = start_z + 2 * spacing <= height
# So start_z <= height - 2*hole_spacing
hole_start_z = 0.0  # We'll start at the bottom (z=0)
if hole_start_z + (num_holes-1)*hole_spacing > height:
    raise ValueError("Holes do not fit within height. Adjust start_z or spacing.")

# Step 6: Calculate z-centers for the holes
hole_centers_z = [hole_start_z + i*hole_spacing for i in range(num_holes)]

# Step 8: Ensure all z-centers are within [0, height]
assert all(0 <= z <= height for z in hole_centers_z), "Hole(s) out of bounds in Z."

# Step 1: Create the base rectangle block
base = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(False, False, False))  # Corner at (0,0,0)
)

# Step 9: Subtract the holes
result = base
for zc in hole_centers_z:
    # Step 3 & 5: Each hole passes through the width (Y), centered in Y, at constant X, at its Z
    # Create a workplane at (hole_centers_x, hole_centers_y, zc), normal to Y ("YZ" plane)
    hole = (
        cq.Workplane("YZ")
        .workplane(offset=hole_centers_x, origin=(0,0,zc))
        .center(hole_centers_y, 0)
        .circle(hole_radius)
        .extrude(width, both=False)
    )
    result = result.cut(hole)

# Export as STL
result.val().exportStl("Const.stl")