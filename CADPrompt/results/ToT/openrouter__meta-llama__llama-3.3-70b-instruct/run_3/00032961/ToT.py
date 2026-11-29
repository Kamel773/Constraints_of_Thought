from cadquery import cq

# Create a new CADQuery assembly
assembly = cq

# Create a sketch of a rectangle with semi-circular ends
rect = cq.Workplane("XY").rect(1.49973,0.16071)

# Combine the rectangle into a single shape and extrude it
shape = rect.extrude(0.05357)

# Fillet the shape
filleted_shape = shape.fillet(0.080357/2)

# Create holes near the center of each semi-circular end
hole1 = cq.Workplane("XY").moveTo(0.075, 0.16071/2).circle(0.040).extrude(0.05357)
hole2 = cq.Workplane("XY").moveTo(1.424, 0.16071/2).circle(0.040).extrude(0.05357)

# Subtract the holes from the filleted shape
result = filleted_shape.cut(hole1).cut(hole2)

# Export the result to an STL file
result.val().exportStl("ToT.stl")