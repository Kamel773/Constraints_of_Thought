import cadquery as cq

# Parameters
t_base = 0.037173   # base length
h_tri = 0.759401    # triangle height
thickness = 0.015931  # extrusion thickness
wall = 0.015  # wall thickness (chosen to create a hollow rack)

# Define the three points of the right-angled triangle
p1 = (0, 0)
p2 = (t_base, 0)
p3 = (0, h_tri)

# Create the outer right-angled triangle sketch
tri = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3])
    .close()
)

# Offset inward to create hollow profile (returns a Workplane with possibly multiple wires)
hollow_profiles = tri.offset2D(-wall)

# Get the wires from the sketches
# selectWires selects outermost first, then inner, etc.
wires = tri.ctx.pendingWires + hollow_profiles.ctx.pendingWires
if len(wires) < 2:
    raise ValueError("Could not create both outer and inner wires.")
outer_wire = wires[0]
inner_wire = wires[1]

# Create face with inner wire as hole
face = cq.Face.makeFromWires(outer_wire, [inner_wire])

# Extrude the hollow face
solid = cq.Workplane("XY").add(face).extrude(thickness)

# Export as STL
solid.val().exportStl("MCTS.stl")