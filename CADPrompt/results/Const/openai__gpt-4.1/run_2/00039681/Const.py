import cadquery as cq

# Parameters
D_outer = 1.0  # Outer diameter of the pipe (arbitrary, as not specified)
inner_d1 = 0.332143  # Inner diameter for the first half
inner_d2 = 0.728571  # Inner diameter for the second half
h1 = 0.242143  # Height of first half
h2 = 0.321568  # Height of second half

total_height = h1 + h2  # Should be 0.563711

# Step 1-3: Create first cross-section (ring)
# Ensure D_outer > inner_d2
if D_outer <= inner_d2:
    D_outer = inner_d2 + 0.2  # Ensure pipe wall exists

# Create first cross-section (ring)
cross_section_1 = (
    cq.Workplane("XY")
    .circle(D_outer/2)
    .circle(inner_d1/2)
    .extrude(h1)
)

# Step 5-7: Create second cross-section (ring) at top face
cross_section_2 = (
    cq.Workplane("XY")
    .circle(D_outer/2)
    .circle(inner_d2/2)
)

# Step 8: Extrude second segment from top face of first segment
# Instead of placeSketch, use loft or directly create the workplane and extrude cut
pipe = (
    cross_section_1
    .faces("+Z")
    .workplane()
    .circle(D_outer/2)
    .circle(inner_d2/2)
    .extrude(h2)
)

# Export as STL
pipe.val().exportStl("Const.stl")