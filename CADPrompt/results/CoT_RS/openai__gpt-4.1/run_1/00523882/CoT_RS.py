import cadquery as cq

# --- First Trapezoidal Prism Parameters ---
base1 = 1.11043      # base length
top1 = 0.55953       # top length
height1 = 0.625913   # trapezoid height (vertical)
width1 = 1.0011      # extrusion width

# --- Second Trapezoidal Prism Parameters ---
base2 = 1.27908      # base length
top2 = 0.619642      # top length
height2 = 0.75       # trapezoid height (vertical)
width2 = 0.201835    # extrusion width (substantially less than first)

# Helper: Create right trapezoidal wire in XY plane at origin, with base on Y=0
# All trapezoids are aligned such that their base sits on Y=0, centered at X=0.
def trapezoid_wire(base, top, height):
    dx = (base - top) / 2
    points = [
        (-base/2, 0),
        (base/2, 0),
        (top/2, height),
        (-top/2, height)
    ]
    # Use .polyline instead of .segment (polyline expects a list of points)
    return cq.Sketch().polyline(points).close()

# --- Create first trapezoidal prism ---
trapezoid1 = (
    cq.Workplane("XY")
    .placeSketch(trapezoid_wire(base1, top1, height1))
    .extrude(width1)
)

# --- Create second trapezoidal prism ---
trapezoid2_sketch = trapezoid_wire(base2, top2, height2)
trapezoid2_body = (
    cq.Workplane("XY")
    .placeSketch(trapezoid2_sketch)
    .extrude(width2)
)

# --- Position the second prism ---
# The second prism is less wide; align it along X
trapezoid2_body_aligned = (
    trapezoid2_body
    .rotate((0,0,0), (0,1,0), 90)
    .translate((base1/2 + width2/2, 0, 0))
)

# --- Combine the prisms ---
result = trapezoid1.union(trapezoid2_body_aligned)

# --- Export to STL ---
result.val().exportStl("CoT_RS.stl")
