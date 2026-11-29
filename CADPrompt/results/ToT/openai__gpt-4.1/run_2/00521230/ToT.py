import cadquery as cq

# Parameters
dia_cyl = 0.02262  # Cylinder diameter (units)
height_cyl = 0.75  # Cylinder height (units)
dia_hole = 0.015476  # Hole diameter (units)

# Edge distances for holes
# Hole 1 (top): distance from top = 0.004167 units
# Hole 2 (bottom): distance from bottom = 0.123228 units
# Hole 3 (bottom): distance from bottom = 0.06399 units

# Create main cylinder
result = cq.Workplane("XY").circle(dia_cyl/2).extrude(height_cyl)

# --- Hole positions ---
# All holes go through the cylinder's diameter (X direction), and are centered in Y
# Hole 1: from top (z = height_cyl - 0.004167)
hole1_z = height_cyl - 0.004167 - height_cyl/2  # CadQuery default is center at Z=0
# Holes 2 and 3: from bottom (z = 0.123228, 0.06399)
hole2_z = 0.123228 - height_cyl/2
hole3_z = 0.06399 - height_cyl/2

# Drill holes
for zc in [hole1_z, hole2_z, hole3_z]:
    result = (
        result.faces(">Z").workplane(centerOption='CenterOfMass')
        .transformed(offset=(0, 0, zc))
        .hole(dia_hole, height_cyl)
    )

# Final orientation: rotate to lay cylinder horizontally (Z up, X along cylinder) if desired
# For example, rotate -90 degrees about Y, then move so base is at Z=0
result = result.rotate((0,0,0), (0,1,0), -90)

# Export to STL
result.val().exportStl("ToT.stl")