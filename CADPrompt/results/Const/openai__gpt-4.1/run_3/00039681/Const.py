import cadquery as cq

# Step 1: Define total height
total_height = 0.56371

# Step 2: Height for first (lower) half
lower_half_height = 0.242143

# Step 3: Height for second (upper) half
upper_half_height = 0.321568

# Step 4: Choose an outer diameter (must be larger than both inner diameters)
small_inner_diameter = 0.332143
large_inner_diameter = 0.728571
outer_diameter = 1.0  # Chosen arbitrarily > 0.728571; can be changed as needed

# Step 5-7: Create first half (lower) as annular cylinder
pipe = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .circle(small_inner_diameter/2)
    .extrude(lower_half_height)
)

# Step 8-10: Create second half (upper) with larger hole, extrude from top face
pipe = (
    pipe
    .faces("+Z")
    .workplane(centerOption='CenterOfMass')
    .circle(outer_diameter/2)
    .circle(large_inner_diameter/2)
    .extrude(upper_half_height)
)

# Step 11: Alignment is ensured by concentric sketching on same axis, as above

# Export to STL
pipe.val().exportStl("Const.stl")