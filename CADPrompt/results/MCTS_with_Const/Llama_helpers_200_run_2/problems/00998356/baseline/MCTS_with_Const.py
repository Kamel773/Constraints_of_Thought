import cadquery as cq
from cadquery import selectors
# Create a 2D sketch of an isosceles triangle
result = (cq.Workplane("XY")
        .moveTo(-0.595715, 0)
        .lineTo(0.595715, 0)
        .lineTo(0, 0.85714)
        .close()
           # Round the edges of the two bottom corners of the triangle
        .fillet(0.094286)
           )
# Cut off the top corner of the triangle with a straight line
result = result.faces().edges().filter(lambda e: e.Length() == 1.19143).first().centerLine().moveTo(0, -0.214604).lineTo(0, 0.85714 - 0.214604).cons()
# Sketch a small circular hole with a diameter of 0.094286 units near each corner of the triangle
hole1 = cq.Workplane("XY").moveTo(-0.595715 + 0.047143, 0.047143).circle(0.047143).cons()
hole2 = cq.Workplane("XY").moveTo(0.595715 - 0.047143, 0.047143).circle(0.047143).cons()
result = result.cut(hole1).cut(hole2)
# Extrude the 2D sketch to a height of 0.085714 units
result = result.extrude(0.085714)
# Cut a rectangular section from the top flat edge
result = result.faces().filter(lambda f: f.normal().z > 0.5).first().fillet(0.042857)
# Cut a cylindrical hole near the base center
result = result.cut(cq.Workplane("XY").moveTo(0, 0).circle(0.047143).extrude(0.085714))
# Export the final solid using STL format
result.val().exportStl("MCTS_with_Const.stl")