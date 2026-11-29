import cadquery as cq

# Dimensions
cyl_diam = 0.02262
cyl_height = 0.75
hole_diam = 0.015476

# Distance from edges for holes
hole1_from_top = 0.004167  # near the top face
hole2_from_bottom = 0.123228  # near the bottom face
hole3_from_bottom = 0.06399  # slightly closer to center than hole2

# Calculate Z-positions for holes
# Cylinder is centered at (0,0,0), Z runs from -cyl_height/2 to +cyl_height/2
z_top = cyl_height / 2
z_bottom = -cyl_height / 2

z_hole1 = z_top - hole1_from_top  # Near top face
z_hole2 = z_bottom + hole2_from_bottom  # Near bottom face
z_hole3 = z_bottom + hole3_from_bottom  # Also near bottom, but closer to center

# Create base cylinder
part = cq.Workplane("XY").circle(cyl_diam / 2).extrude(cyl_height)

# Cut hole 1 (near top)
part = part.faces(">Z").workplane(centerOption="CenterOfMass").transformed(offset=(0,0,z_hole1-z_top)).hole(hole_diam)

# Cut hole 2 (near bottom)
part = part.faces("<Z").workplane(centerOption="CenterOfMass").transformed(offset=(0,0,z_hole2-z_bottom)).hole(hole_diam)

# Cut hole 3 (also near bottom, but at different distance)
part = part.faces("<Z").workplane(centerOption="CenterOfMass").transformed(offset=(0,0,z_hole3-z_bottom)).hole(hole_diam)

# Optional: rotate and translate for proper orientation (example: stand upright)
# For example, rotate so that cylinder axis is along Y (if needed):
# part = part.rotate((0,0,0), (1,0,0), 90)

# Export
part.val().exportStl("MCTS.stl")