import cadquery as cq

# Define parameters
outer_length = 1.5
outer_width = 1.5
outer_corner_radius = 0.157235
extrude_height = 0.655147

inner_length = 1.44759
inner_width = 1.44759
inner_corner_radius = 0.13103

# Step 1: Sketch the outer square with rounded corners
outer_profile = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
)

# Step 2: Extrude the profile to create the mold base
mold_solid = outer_profile.extrude(extrude_height)

# Step 3: Fillet the edges AFTER extrusion (to ensure solid exists)
mold_solid = mold_solid.edges().fillet(outer_corner_radius)

# Step 4: Sketch the inner (cavity) profile on the top face
# Select the top face
inner_profile = (
    mold_solid.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(inner_length, inner_width)
)

# Step 5: Cut the cavity by extruding negatively from the top face
# Fillet done after cut to ensure valid edges
mold_with_cavity = inner_profile.cutBlind(-extrude_height)

# Step 6: Fillet the inner cavity corners (optional; comment out if not desired)
# Correct approach: Get the top face, get all wires (perimeters) from it, fillet the cavity wire (if present)
faces_top = mold_with_cavity.faces("+Z")
top_face = faces_top.val()  # 'val()' returns a Face, not a Vector
wires = list(top_face.Wires())  # Use .Wires() for a Face object
if len(wires) > 1:
    # The second wire is the cavity perimeter
    cavity_wire = wires[1]
    # Select only the edges of the cavity wire for filleting
    for edge in cavity_wire.Edges():
        mold_with_cavity = mold_with_cavity.edges(cq.selectors.EdgeSelector(edge)).fillet(inner_corner_radius)

# Step 7: Center the object vertically so base is at z = -extrude_height/2
dz = extrude_height / 2.0
final_solid = mold_with_cavity.translate((0, 0, dz))

# Export the result
final_solid.val().exportStl("Const.stl")