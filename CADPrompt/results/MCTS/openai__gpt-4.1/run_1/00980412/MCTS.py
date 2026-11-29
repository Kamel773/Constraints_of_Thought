import cadquery as cq

# Parameters
g_base = 0.037173
height = 0.759401
thickness = 0.015931
wall = 0.015  # Reasonable wall thickness given the small base

# Points for the right-angled triangle (right angle at (0, 0))
p1 = (0, 0)
p2 = (g_base, 0)
p3 = (0, height)

# Create main triangle wire
triangle_wire = cq.Workplane("XY").polyline([p1, p2, p3]).close().wires().val()

# Offset inward to create a hollow profile
inner_wire = triangle_wire.offset2D(-wall, kind='arc')[0]  # offset2D returns a list

# Create a face with a hole using the outer and inner wires
hollow_face = cq.Face.makeFromWires(triangle_wire, [inner_wire])

# Extrude to thickness
rack = cq.Workplane("XY").add(hollow_face).extrude(thickness)

# Export to STL
rack.val().exportStl("MCTS.stl")