from cadquery import cq

# Sketch a rectangle
rect = cq.Workplane("XY").rect(1.49973, 0.16071)

# Create semi-circular ends by filleting the rectangle
semi_circular_ends = rect.fillet(0.080357)

# Extrude the shape
extruded_shape = semi_circular_ends.extrude(0.05357).vals()

# Create two holes near the center of the semi-circular ends
hole1 = cq.Workplane("XY").moveTo(0.739865, 0.080357).circle(0.080357/2).extrude(0.05357).vals()
hole2 = cq.Workplane("XY").moveTo(0.759865,-0.080357).circle(0.080357/2).extrude(0.05357).vals()

# Cut out the holes from the extruded shape
result = extruded_shape[0].cut(hole1[0]).cut(hole2[0])

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")