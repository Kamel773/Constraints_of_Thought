import cadquery as cq

# Cylinder dimensions
cyl_diameter = 0.02262  # units
cyl_height = 0.75      # units

# Hole dimensions
hole_diameter = 0.015476  # units
hole_radius = hole_diameter / 2

# Hole positions (distances from respective edges)
hole1_from_top = 0.004167      # units (near top)
hole2_from_bottom = 0.123228   # units (near bottom)
hole3_from_bottom = 0.06399    # units (slightly closer to center than hole2)

# Create the main cylinder (centered at (0,0,0), lying along Z axis)
model = (
    cq.Workplane("XY")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Cut hole 1: near the top face (distance from top edge)
model = (
    model.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter, depth=cyl_height - hole1_from_top)
)

# Cut hole 2: near the bottom face (distance from bottom edge)
model = (
    model.faces("-Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter, depth=cyl_height - hole2_from_bottom)
)

# Cut hole 3: also near the bottom, but closer to center
model = (
    model.faces("-Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter, depth=cyl_height - hole3_from_bottom)
)

# Rotate and translate for proper orientation if needed
# (Assumption: rotate 90 deg about X axis, then origin at (0,0,0))
final_model = model.rotate((0,0,0), (1,0,0), 90)

# Export as STL
final_model.val().exportStl("MCTS.stl")