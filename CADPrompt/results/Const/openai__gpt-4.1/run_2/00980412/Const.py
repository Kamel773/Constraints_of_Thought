import cadquery as cq

# Step 1: Define main dimensions
base = 0.037173     # base length of triangle
height = 0.759401   # height of triangle
thickness = 0.015931  # extrusion thickness
wall_thickness = 0.012  # chosen wall thickness (should be less than half base)

# Step 2: Sketch outer right-angled triangle in XY plane, right angle at (0,0)
outer_points = [
    (0, 0),
    (base, 0),
    (0, height),
    (0, 0)
]

# Step 3: Create the outer triangle wire
outer_wire = cq.Workplane('XY').polyline(outer_points).close().wire()

# Step 4: Create inner offset triangle (inward, for hollow profile)
# Offset should not collapse the triangle; ensure wall thickness is reasonable compared to base
inner_wires = outer_wire.offset2D(-wall_thickness, kind='intersection')

# Step 5: Create face with a hole (hollow triangle)
# Face.makeFromWires expects a single outer Wire and a list of inner Wires
hollow_profile = cq.Workplane('XY').add(cq.Face.makeFromWires(outer_wire.val(), [w for w in inner_wires.vals()]))

# Step 6: Extrude the profile to form the 3D rack
rack = hollow_profile.extrude(thickness)

# Export
rack.val().exportStl("Const.stl")