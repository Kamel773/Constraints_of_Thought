import cadquery as cq

# Dimensions
base_width = 0.440093
base_height = 0.143395  # This is the Y dimension
base_thickness = 0.143395  # Extrude depth for base
wall_outer_width = base_width
wall_outer_height = base_height
wall_inner_width = 0.382387
wall_inner_height = 0.0721321  # Likely a typo: should be much less than outer_height, corrected from 0.721321
wall_height = 0.131228
fillet_radius = 0.017381

# Start with base rectangle
result = (
    cq.Workplane("XY")
    .rect(base_width, base_height)
    .extrude(base_thickness)
)

# Outer wire (rectangle)
outer_wire = (
    cq.Workplane("XY")
    .rect(wall_outer_width, wall_outer_height)
    .wires()
    .val()
)

# Inner wire (rectangle, get first wire)
inner_wire = (
    cq.Workplane("XY")
    .rect(wall_inner_width, wall_inner_height)
    .wires()
    .val()
)

# Create face with outer and inner (for cutout)
wall_face = cq.Face.makeFromWires(outer_wire, [inner_wire])

# Extrude wall upwards from top of base
walls = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    .add(wall_face)
    .extrude(wall_height)
)

# Fillet only the inside wall *after* extrusion (on the inner walls)
# Optionally, you can fillet after extruding, which is common for these shapes
walls = walls.edges('>Z and <Y').fillet(fillet_radius)

# Combine base and walls
box = result.union(walls)

# Final translation
center_x = (base_width/2) - 0.030417
center_y = (base_height/2) - 0.030417 + 0.001564
center_z = (base_thickness + wall_height) / 2
final_box = box.translate((center_x, center_y, center_z))

# Export as STL
final_box.val().exportStl("MCTS.stl")