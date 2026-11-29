import cadquery as cq

# Step 1: Define the triangle dimensions
base = 0.037173
height = 0.759401
# Step 4: Wall thickness is the minimum of 0.015931 or half the base
wall_thickness = min(0.015931, 0.5 * base)  # wall_thickness = 0.015931
extrude_thickness = 0.015931

# Step 2: Sketch the right-angled triangle on the XY plane
# Place right angle at (0, 0), base along X axis, height along Y axis
triangle_pts = [
    (0, 0),
    (base, 0),
    (0, height),
]

# Step 3: Make a wire and then face for the outer triangle
triangle_wire = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
)

# Outer face
outer_face = triangle_wire.close().faces().val()

# Get the outer wire (perimeter)
outer_wire = outer_face.Wires()[0]

# Offset the triangle inwards for the inner wire (returns list of wires)
inner_wires = outer_wire.offset2D(-wall_thickness, kind='arc')
# inner_wires is a list, typically of one wire
inner_wire = inner_wires[0]

# Construct the hollow face (profile with hole)
hollow_face = cq.Face.makeFromWires(outer_wire, [inner_wire])

# Step 5: Extrude the hollow profile
rack = cq.Workplane("XY").add(hollow_face).extrude(extrude_thickness)

# Export to STL
rack.val().exportStl("Const.stl")