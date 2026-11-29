import cadquery as cq

# Parameters for first trapezoidal prism
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

# Parameters for second trapezoidal prism
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

# Helper function to build a closed wire profile for a trapezoid
# as Sketch is not supported directly by placeSketch in current CadQuery versions
# Use .polyline() + .close() on Workplane instead

def make_trapezoid_profile(wp, base, top, height):
    points = [
        (-base/2, 0),
        (base/2, 0),
        (top/2, height),
        (-top/2, height),
        (-base/2, 0)
    ]
    return wp.polyline(points).close()

# Create first trapezoid solid
trapezoid1 = (
    make_trapezoid_profile(cq.Workplane("XY"), base1, top1, height1)
    .extrude(width1)
)

# Create second trapezoid solid
trapezoid2 = (
    make_trapezoid_profile(cq.Workplane("XY"), base2, top2, height2)
    .extrude(width2)
)

# Position and rotate the second trapezoid
trapezoid2_aligned = (
    trapezoid2
    .rotate((0, 0, 0), (0, 0, 1), 90)  # rotate so extrusion is along Y
    .translate((base1/2, 0, 0))         # move next to trapezoid1
)

# Combine both solids
result = trapezoid1.union(trapezoid2_aligned)

# Export to STL
result.val().exportStl("CoT.stl")
