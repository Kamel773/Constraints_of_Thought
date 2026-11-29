import cadquery as cq

# First trapezoid parameters
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

# Second trapezoid parameters
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

# Helper function to create a right trapezoid as a wire, bottom left at (0,0)
def right_trapezoid_wire(base, top, height):
    # The right (vertical) side is at x = base
    # The top is parallel to base, offset along y by height, and offset along x so top right is above bottom right
    offset = base - top
    pts = [
        (0, 0),                   # bottom left
        (base, 0),                # bottom right
        (base, height),           # top right
        (offset, height),         # top left
        (0, 0)                    # close
    ]
    return cq.Workplane("XY").polyline(pts).close()

# Create first trapezoidal prism
trapezoid1 = right_trapezoid_wire(base1, top1, height1).extrude(width1)

# Create second trapezoidal prism
trapezoid2_profile = right_trapezoid_wire(base2, top2, height2)
trapezoid2 = trapezoid2_profile.extrude(width2)

# Centering along Z: place the middle of trapezoid2's width at the midpoint of width1
z_offset = (width1 - width2) / 2.0

t2 = trapezoid2.rotate((0,0,0), (0,1,0), -90)   # Rotate to extrude along X
# After rotation, translate so that its left face is at x=base1, bottom at y=0, and centered in z
# After rotation, extrusion is along X, left face at x=0, so translate by base1 along X
# The profile's bottom is at y=0, so Y is 0
# The prism's width is now along Z, so move by z_offset

t2 = t2.translate((base1, 0, z_offset))

# Combine the two parts
result = trapezoid1.union(t2)

# Export as STL
result.val().exportStl("MCTS.stl")