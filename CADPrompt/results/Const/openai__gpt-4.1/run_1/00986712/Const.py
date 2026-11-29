import cadquery as cq

# Parameters
length = 0.875  # X direction (long)
width = 0.15    # Y direction (short)
extrude_height = 1.5  # Z direction
fillet_radius = 0.25
hole_diameter = 0.3
hole_radius = hole_diameter / 2
hole_count = 2
hole_offset_x = -0.639071  # offset relative to rectangle length (X)
hole_offset_z = -0.639071  # offset relative to extrude height (Z)

# Base sketch - rectangle centered at origin
base = (
    cq.Workplane("XY")
    .rect(length, width)
)

# Fillet only two corners along one long edge (let's pick the bottom edge, Y = -width/2)
# Correct usage: pass the lambda directly to .vertices(), but it needs to return True/False per vertex; 
# BUT in cadquery, .vertices() expects a selector string, a selector object, or a callable that returns a boolean.
# The issue was trying to pass a lambda, but CadQuery expects a callable that returns True/False on each vertex. 
# The attribute error likely comes from an old version or from syntax quirks. 
# Instead, use .vertices("<Y and (not >X) and (not <X)") if you want the two vertices on the -Y edge, or with a custom function.
# We can select the two vertices with: (lambda v: abs(v.Y + width/2) < 1e-6)

base = base.vertices(lambda v: abs(v.Y + width/2) < 1e-6).fillet(fillet_radius)

# Extrude
solid = base.extrude(extrude_height)

# The holes should be on the same face as the fillets, i.e., the bottom long edge
# Place holes close to those corners, but shifted by offsets
# The centers are computed as:
# X: -length/2 + abs(hole_offset_x) for left hole, +length/2 - abs(hole_offset_x) for right hole
# Z: -extrude_height/2 + abs(hole_offset_z) (i.e., near bottom face)
# Y: -width/2 (on the long edge)

hole_y = -width/2  # Same Y as filleted edge
hole_z = -extrude_height/2 + abs(hole_offset_z)
hole_xs = [
    -length/2 + abs(hole_offset_x),
    length/2 - abs(hole_offset_x)
]

# Drill holes from the side face inward
# We'll use faces("<Y") to select the -Y face (long edge with fillets)
# Then use workplane(centerOption='CenterOfMass') to locate the correct location
result = solid
for x in hole_xs:
    result = (
        result.faces("<Y").workplane(centerOption='CenterOfMass')
        .center(x, hole_z)
        .hole(hole_diameter)
    )

# Export
result.val().exportStl("Const.stl")