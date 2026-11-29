import cadquery as cq

# Parameters
o_length = 1.5  # Outer square length/width
outer_fillet_radius = 0.157235
height = 0.655147

i_length = 1.44759  # Inner square length/width
inner_fillet_radius = 0.13103

# Start with the outer square (extrude first, then fillet the outer vertical edges only)
mold = (
    cq.Workplane('XY')
    .rect(o_length, o_length)
    .extrude(height)
    .edges('|Z').fillet(outer_fillet_radius)  # Fillet only vertical edges
)

# Create the cutting profile: inner square with filleted vertical edges, extruded down
cut_profile = (
    cq.Workplane('XY')
    .rect(i_length, i_length)
    .extrude(height)
    .edges('|Z').fillet(inner_fillet_radius)
)

# Position the cut_profile so its top face aligns with the mold's top face
# Since cut_profile is extruded up from Z=0, need to move it up so its top at z=height
cut_profile = cut_profile.translate((0, 0, height))

# Cut the profile from the mold
mold = mold.cut(cut_profile)

# Center the object vertically by translating down by half its height
mold = mold.translate((0, 0, -height / 2))

# Export as STL
mold.val().exportStl("CoT.stl")
