import cadquery as cq

# Step 1: Define parameters
length = 0.058594  # X direction
width = 0.75      # Y direction
height = 0.216797 # Z direction

# Step 2: Calculate fillet radius
fillet_radius = height - 0.1875

# Step 3: Create base rectangle (centered at origin)
rect_profile = cq.Workplane("XY").rect(length, width, centered=True)

# Step 4: Extrude to height first to get a solid
solid = rect_profile.extrude(height)

# Step 5: Fillet the two right vertical edges (X = length/2)
# Select the vertical edges on the right side (maximum X)
solid_with_fillet = (
    solid
    .edges("|Y and >X")
    .fillet(fillet_radius)
)

# Export to STL
solid_with_fillet.val().exportStl("Const.stl")