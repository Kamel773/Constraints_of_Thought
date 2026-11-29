import cadquery as cq

# Dimensions
plate_size = 1.3125            # inches (square side)
plate_thickness = 0.0625       # inches
hole_diameter = 0.05           # inches
hole_offset = 0.125            # distance from each edge to hole center

cyl_outer_diameter = 1.0       # inches
cyl_inner_diameter = 0.9375    # inches
cyl_height = 0.6875            # inches

z_translation = 0.03125        # inches

# 1. Create the base square plate
plate = (
    cq.Workplane("XY")
      .rect(plate_size, plate_size)
      .extrude(plate_thickness)
)

# 2. Add four holes near corners
corner_positions = [
    (+plate_size/2 - hole_offset, +plate_size/2 - hole_offset),
    (-plate_size/2 + hole_offset, +plate_size/2 - hole_offset),
    (-plate_size/2 + hole_offset, -plate_size/2 + hole_offset),
    (+plate_size/2 - hole_offset, -plate_size/2 + hole_offset)
]

plate = (
    plate.faces('>Z')
         .workplane(centerOption="CenterOfMass")
         .pushPoints(corner_positions)
         .hole(hole_diameter)
)

# 3. Create hollow cylinder (tube) and position it so it intersects the plate in the middle and extends through it
# The cylinder should be centered at the plate's center.
cylinder = (
    cq.Workplane("XY")
      .circle(cyl_outer_diameter/2)
      .circle(cyl_inner_diameter/2)
      .extrude(cyl_height)
)

# The bottom of the cylinder should start at Z=0 (same as plate base), so it will pass entirely through the thin plate

# 4. Combine the plate and the cylinder (union)
assembly = plate.union(cylinder)

# 5. Translate the entire assembly in Z by 0.03125 inches
assembly = assembly.translate((0, 0, z_translation))

# 6. Export as STL
assembly.val().exportStl("MCTS.stl")